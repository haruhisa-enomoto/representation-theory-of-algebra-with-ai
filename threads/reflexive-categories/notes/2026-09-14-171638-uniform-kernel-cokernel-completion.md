# A uniform completion by kernel–cokernel pairs

Date: 2026-09-14T17:16:38+09:00
Agent: /root
Status: proved/agent

## Scope

The owner distinguishes uniform operations defined on all algebras or a
specified category class from closure operators chosen separately in one
fixed category. The latter do not supply evidence against classification of
the former. This note gives a uniform construction on the entire essentially
small Hom-finite additive idempotent-complete k-linear domain.

The construction modifies the preceding derived-generation operation Δ.
It uses all categorical kernel–cokernel pairs and elementary two-out-of-three
closure, rather than the maximal exact structure and a derived category.
No equality of the two constructions in general is asserted. In particular,
the unrestricted idempotence problem for the original Δ is not settled here.

## Kernel and cokernel detection

Put E=ref_fp C, identifying C with its representables P_c. The dual of a
right C-module is F*=Hom_C(F,C), with F*(c)=Hom_C(F,P_c).
Let V be any full additive subcategory with C⊆V⊆E.

**Lemma 1.** The inclusion V→E preserves and reflects every kernel and
every cokernel that exists in V. Consequently a diagram X→Y→Z with
objects in V is a kernel–cokernel pair in V exactly when it is one in E.

**Proof.** Suppose i:X→Y is a kernel of p:Y→Z in V. Test its universal
property on each P_c∈C. Yoneda says that

    0→X(c)→Y(c)→Z(c)

is exact. Thus i is a kernel in Mod C, hence in its full subcategory E.

Suppose p:Y→Z is a cokernel of i:X→Y in V. Testing against each P_c
gives an exact sequence of left C-modules

    0→Z*→Y*→X*.

For T∈E, applying Hom_{Cᵒᵖ}(T*,−) and using the duality on reflexives
gives

    0→Hom_C(Z,T)→Hom_C(Y,T)→Hom_C(X,T).

This is precisely the cokernel universal property in E. Reflection follows
by restricting a universal property to the full subcategory V. ∎

Thus, for a diagram of objects of E, being a kernel–cokernel pair is
equivalent to the two module-theoretic conditions

    0→X→Y→Z exact in Mod C,
    0→Z*→Y*→X* exact in Mod(Cᵒᵖ).                 (1)

Neither display asserts surjectivity at its rightmost term. The argument
does not require all kernels or cokernels to exist. It also does not assert
that all these pairs constitute a Quillen exact structure.

This is the useful transport consequence of two-sided density: categorical
kernel and cokernel relations do not change between these intermediate
categories. Stability of a pair under arbitrary external pushouts and
pullbacks is a stronger property, not proved by the lemma.

## The operation

Define κ(C) to be the smallest full replete additive summand-closed
subcategory of E containing C and satisfying:

    For every categorical kernel–cokernel pair X→Y→Z in E,
    if two of X,Y,Z belong to κ(C), then the third belongs to κ(C). (2)

Equivalently start with C, adjoin the third terms of all eligible pairs,
take additive summand-closure, and repeat. The union over the finite stages
is closed under (2), because every rule has finitely many premises. This is
an existence construction, not a claim of a finite terminating algorithm.

For an algebra, κ(A) abbreviates κ(proj A), regarded inside ref A.
The construction chooses no auxiliary module. It is invariant under k-linear
equivalence, Hom-finite, essentially small and idempotent complete, and

    proj C⊆κ(C)⊆ref_fp C.                              (3)

Algebra duality exchanges the first and third terms of a pair, so

    κ(C)ᵒᵖ≃κ(Cᵒᵖ).

**Theorem 2.** On the entire stated domain κ satisfies the restriction
condition (R). In particular Yoneda induces

    κ(κ(C))≃κ(C).                                      (4)

**Proof.** Take C⊆U⊆κ(C). The established reflexive restriction theorem
gives a fully faithful functor

    j:ref_fp U→ref_fp C=E.

For H in its domain, F=jH satisfies

    H≅Hom_C(−,F)|U,        H*|C≅F*.                    (5)

Both finite-presentation assertions for F follow by restricting finite
presentations of H and H*: the restricted representables are objects of U
and their duals, hence finitely presented on the appropriate sides. This
uses closure of finitely presented modules under cokernels, not coherence.

Identify the essential image of j with V⊆E. It contains U and hence C.
Lemma 1 therefore says that j preserves kernel–cokernel pairs. The inverse
image under j of κ(C) is additive, summand-closed, contains all representable
U-modules, and is closed under the rule (2). By the defining minimality,

    j(κ(U))⊆κ(C).                                      (6)

This is (R). If U=κ(C), (6) says that F=jH is an object of U for every
H∈κ(U). Formula (5) then identifies H with the representable U(−,F).
All representables belong to κ(U), proving (4). ∎

No essential-surjectivity assertion about j is used. In particular the
potential failure of finite presentation for Hom_C(−,F)|U at unrelated
F∈E is not an obstacle to this proof.

As for the earlier coherent rules, every κ-equivalence class has its
canonical maximum category κ(C), under the compatible Yoneda embeddings.
If κ(C) has finite additive type, the endomorphism algebra of its basic
additive generator is a maximum algebra representative.

## A small uniform family of rules

The proof works if, once and for all inputs, one chooses any subset of the
following three implications for kernel–cokernel pairs:

    X,Z selected ⇒ Y selected;          extension closure,
    Y,Z selected ⇒ X selected;          kernel closure for such pairs,
    X,Y selected ⇒ Z selected.          cokernel closure for such pairs.

Take the smallest additive summand-closed subcategory containing C and
closed under the chosen implications, always inside ref_fp C. Every such
uniform prescription satisfies (R) and is idempotent. The empty choice is
proj and the full choice is κ. Opposites exchange the last two choices.
This yields eight prescriptions, not a proof that all eight operations
are distinct or a classification of arbitrary natural operations.

There is a sharp distinction from taking kernels of arbitrary maps.
Every F∈ref_fp C is already a kernel in E of a map between old
representables: dualize a finite presentation of F*. Every such F is also
a cokernel in E of a map between old representables, by its own finite
presentation. Thus either unrestricted kernel closure or unrestricted
cokernel closure immediately yields the entire ref_fp C. Requiring the
map to participate in a kernel–cokernel pair is a substantive restriction.

## Finite enlargements and comparison of algebras

**Theorem 3.** Let A be finite-dimensional, M∈ref A and A∈add M. Put
Γ=End_A(M). The reflexive equivalence Hom_A(M,−) identifies κ(A) with
κ(Γ) if and only if M∈κ(A).

**Proof.** Under the reflexive enlargement equivalence both constructions
take place in the same additive category E=ref A. Their generating
subcategories are add A and add M. Additive equivalence preserves all
kernel–cokernel pairs, so κ(Γ) identifies with the closure of add M
under (2). If M∈κ(A), this closure equals κ(A), since it both contains
add A and is contained in its closure. Conversely equality of closures
forces M, which is the image of a representable, to belong to κ(A). ∎

This theorem requires no finite-type assumption on ref A or κ(A).
It applies to every uniform subset of the three implications as well.

**Corollary 4.** For finite-dimensional A and B,

    κ(A)≃κ(B)

as k-linear categories if and only if there are X∈κ(A), Y∈κ(B) with

    End_A(A⊕X)≅End_B(B⊕Y)                              (7)

as k-algebras. Thus κ-equivalence is generated by the permitted finite
enlargements A↝End_A(A⊕X), X∈κ(A), and their inverses. Two steps suffice.

**Proof.** Given an equivalence, the established extension theorem for
intermediate categories extends it to ref A≃ref B. Work in this common
reflexive category and denote the images of the regular objects by a,b.
Both belong to the common κ-category. The endomorphism algebra of a⊕b
gives (7), taking the inverse image of b over A and the image of a over B.
Conversely Theorem 3 identifies both κ-categories with that of the common
endomorphism algebra. ∎

## Strictness and failure of a least representative

The symbolic examples in the
[derived-generation note](2026-09-14-164951-derived-generation-inside-reflexive-completion.md)
also apply to κ. In each example the common reflexive category is mod R,
so its categorical kernel–cokernel pairs are precisely its short exact
sequences. Closure (2) is then the usual thick closure in the abelian
category. In particular κ is contained in the module part of the derived
thick closure used there, since short exact sequences give triangles.

First let R=k(0→1→2→0)/rad³, let S_i be its simples, let L_i have
factors S_i,S_{i+1}, and set A=End_R(R⊕S_0). Under ref A≃mod R,

    proj A=add(R⊕S_0),
    κ(A)=add(R⊕S_0⊕L_1),
    ref A=mod R.

The sequence 0→L_1→P_0→S_0→0 supplies the required lower bound.
The earlier stable-category calculation supplies the upper bound for the
derived closure, hence also for κ. The indecomposable counts are 4,5,9,
and A is connected. Thus neither inclusion in (3) is always equality.

Next let R=k[t]/(t³), S=R/(t), L=R/(t²), and write

    A_S=End_R(R⊕S),   A_L=End_R(R⊕L),
    Γ=End_R(R⊕S⊕L).

The short exact sequence 0→L→R→S→0 proves

    κ(A_S)=κ(A_L)=κ(Γ)=mod R

under their reflexive equivalences. By contrast κ(R)=proj R: over this
self-injective algebra, a short exact sequence with two projective terms
has the third projective, using projectivity or injectivity as appropriate.

The reflexive class has exactly the four basic representatives R,A_S,A_L,Γ,
by the established minimum and finite-type classification. Corollary 4 (or
the general extension theorem) puts every algebra κ-equivalent to mod R
in this reflexive class. Thus the κ-class contains exactly the last three,
of dimensions 6,9,14. The first two are incomparable minimal representatives;
Γ is maximum. There is no least algebra representative.

This also distinguishes κ from the perfect-reflexive operation Θ:

    Θ(A_S)=proj A_S,       κ(A_S)=ref A_S.

The nonprojective reflexive object corresponds to L, whose nontrivial
periodic projective resolution over A_S was proved in the cited note.
All these examples are symbolic over every field; no new computation is
claimed or required.

## Terminology and limits

The familiar exact-category term is thick closure: closure under summands
and two-out-of-three for conflations. A checked source is Apostolos
Beligiannis and Henning Krause, *Thick subcategories and virtually Gorenstein
algebras*, arXiv:math/0608710v1, local source
`references/items/arxiv/math-0608710v1/source/arxiv-source.tex`, lines
205–215 and 786–790. Here (2) deliberately uses every categorical
kernel–cokernel pair, including when these do not form an exact structure.
The symbol κ and the phrase kernel–cokernel closure specify the construction
in this note; the source is not cited for its uniform idempotence theorem.
No priority claim is made.

The result supplies a different uniform mechanism alongside initial Ext
comparison and finite-resolution substitution. It does not classify all
uniform natural operations, prove there are unmanageably many of them, or
make arbitrary fixed-category choices into such operations.

The original Δ uses stable pairs through the maximal exact structure and
then derived generation. Lemma 1 does not automatically transport that
stability condition, nor equate derived generation with elementary closure
under pairs. Its unrestricted idempotence remains a separate question.

## Canonical implications

The full-domain completion theorem and finite common-enlargement criterion
are new durable results at proved/agent. Claim 70's three-representative
example extends to κ. The owner direction now explicitly distinguishes
uniform constructions from closure choices within a fixed maximum. The
finite-type Δ theorem is retained with its original scope.
