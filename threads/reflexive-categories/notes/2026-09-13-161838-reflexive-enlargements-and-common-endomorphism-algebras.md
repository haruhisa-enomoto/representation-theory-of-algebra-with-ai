# Reflexive enlargements and common endomorphism algebras

Date: 2026-09-13T16:18:38+09:00
Agent: /root
Status: proved/agent

## Scope and provenance

This note records the direct argument developed in the owner conversation on
13 September 2026 and checked again during recording. The owner authorized a
new thread and preservation of the proof. It has not been owner-checked or
independently reviewed. No novelty or folklore attribution is established.
The literature comparison below is background, not a dependency of the proof.

Let k be any field. All algebras are finite-dimensional unital k-algebras,
all modules are finite-dimensional, and all functors and algebra isomorphisms
are k-linear. Unless explicitly stated otherwise, modules are right modules.
Multiplication in an endomorphism algebra is composition: ab = a ∘ b.

For a right A-module Z set Z* = Hom_A(Z,A), a left A-module. For a left
A-module L set L* = Hom_{Aᵒᵖ}(L,A), a right A-module. Write ε_Z: Z → Z**
for evaluation, ε_Z(z)(λ) = λ(z). The full subcategory ref A consists of
modules for which ε_Z is an isomorphism. These are duals over the algebra,
not vector-space duals over k. Duals over a different algebra will be named
explicitly when needed.

## Main statement

For finite-dimensional k-algebras A and B, the following are equivalent.

1. ref A and ref B are equivalent as k-linear categories.
2. There are X ∈ ref A and Y ∈ ref B and a k-algebra isomorphism
   End_A(A ⊕ X) ≅ End_B(B ⊕ Y).
3. A and B can be connected, up to k-algebra isomorphism, by finitely many
   operations R ↝ End_R(R ⊕ U), with U ∈ ref R, and their inverses.

In fact, condition 2 gives a connection A ↝ C ↜ B with just two enlargement
steps. The arrows denote operations on algebras, not prescribed algebra
homomorphisms. No extension-closure, (2,2)-condition, dominant-dimension bound,
or finite global dimension is assumed.

## The generator embedding

We first prove a basic fact used on both module sides. Let M be a right
A-module containing A as a direct summand, set C = End_A(M), and give
F(Z) = Hom_A(M,Z) its right C-action f · c = f ∘ c. Then

F: mod A → mod C

is fully faithful, preserves kernels, and reflects isomorphisms.

Here is an explicit proof of full faithfulness. Choose split maps i: A → M
and p: M → A with pi = 1, and put e = ip ∈ C. Then eCe ≅ A and
F(Z)e ≅ Hom_A(A,Z) ≅ Z as right A-modules. A C-linear map
α: F(Z) → F(T) therefore restricts to a right A-linear map u: Z → T.
For z ∈ Z write h_z: A → Z for a ↦ za; the identification is
α(h_z p)i = h_{u(z)}.

For m ∈ M let a_m: A → M send 1 to m. Given f: M → Z, C-linearity for
a_m p ∈ C gives

α(f)a_m = α(f)(a_m p)i = α(f a_m p)i = h_{u(f(m))}.

Evaluating at 1 proves α(f)(m) = u(f(m)). Thus α(f) = uf for every f,
and α = F(u). The restriction to F(Z)e makes u unique. This proves full
faithfulness. Preservation of kernels is the ordinary left exactness of Hom.
Reflection of isomorphisms follows either from full faithfulness or by taking
the e-component.

The same result holds for left A-modules by applying it to Aᵒᵖ.

## Reflexive enlargement lemma

**Lemma.** Suppose M is reflexive and contains A as a direct summand. Then
F = Hom_A(M,−), with C = End_A(M), restricts to a k-linear equivalence

ref A ≃ ref C.

We prove a stronger intermediate identity on all of mod A: F commutes with
algebra double duals, compatibly with evaluation.

### Duality and the endomorphism algebra

Dualizing a map between reflexive modules gives a bijection on Hom spaces:

Hom_A(U,V) ≅ Hom_{Aᵒᵖ}(V*,U*).

Indeed, the inverse to a map t: V* → U* is
ε_V⁻¹ ∘ t* ∘ ε_U. Naturality of evaluation checks that these assignments
are inverse. Consequently, dualization gives a k-algebra isomorphism

Cᵒᵖ ≅ End_{Aᵒᵖ}(M*).

The left module M* contains the left regular module A as a direct summand.
Hence the generator embedding also makes

H(L) = Hom_{Aᵒᵖ}(M*,L)

fully faithful from left A-modules to left C-modules, using the displayed
endomorphism-algebra identification.

### Double duals on all modules

Let Z be any right A-module; Z is not assumed reflexive. Full faithfulness
of F gives a natural isomorphism of left C-modules

Hom_C(F(Z),C) ≅ Hom_A(Z,M).

It sends t: Z → M to the functional f ↦ t ∘ f.
There is also a natural isomorphism

Hom_A(Z,M) ≅ Hom_{Aᵒᵖ}(M*,Z*) = H(Z*).

The map is t ↦ t*. To see it is bijective without assuming Z reflexive,
use the natural transposition isomorphism
Hom_{Aᵒᵖ}(M*,Z*) ≅ Hom_A(Z,M**) and then ε_M: M ≅ M**.
In particular,

F(Z)*_C ≅ H(Z*).

Apply the opposite-side C-dual. Full faithfulness of H gives

Hom_{Cᵒᵖ}(H(Z*),C) ≅ Hom_{Aᵒᵖ}(Z*,M*).

Here H(M*) = End_{Aᵒᵖ}(M*) identifies, as a left C-module, with the left
regular module C; this is the regular module used on the left side.
Finally, transposition gives

Hom_{Aᵒᵖ}(Z*,M*) ≅ Hom_A(M,Z**) = F(Z**).

Combining these identifications yields a natural isomorphism

θ_Z: F(Z)**_C ≅ F(Z**).

It satisfies θ_Z ∘ ε_{F(Z)} = F(ε_Z). For completeness, if f: M → Z,
then ε_{F(Z)}(f) sends the functional represented by t: Z → M to t ∘ f.
Under opposite-side dualization this is f* ∘ t*. Thus the corresponding
map Z* → M* is f*, whose transpose is the map
m ↦ (λ ↦ λ(f(m))) = ε_Z ∘ f. This checks precisely the asserted
compatibility with evaluation, not merely an abstract isomorphism of the
underlying double-dual modules.

Since F reflects isomorphisms, we have proved

F(Z) ∈ ref C  ⇔  Z ∈ ref A.

In particular F restricts to a fully faithful functor ref A → ref C.

### Essential surjectivity

Every reflexive right C-module W admits an exact sequence in mod C

0 → W → C^p → C^q

for finite p and q. To obtain it, take a presentation of the left module
W* by finite free left C-modules, dualize, and identify W** with W.
No assertion that all second syzygies are reflexive is used.

The equivalence add M ≃ proj C induced by F identifies the map
C^p → C^q with F(g) for a map g: M^p → M^q. Put Z = ker g in mod A.
Because F preserves module kernels, F(Z) ≅ W. The preceding equivalence
of reflexivity conditions now implies Z ∈ ref A.

This proves essential surjectivity and the lemma. In particular, taking
M = A ⊕ X proves that every permitted enlargement preserves ref.

## Proof of the common-enlargement characterization

Suppose first that E: ref A → ref B is a k-linear equivalence. Choose
X ∈ ref A together with an isomorphism E(X) ≅ B, and put Y = E(A).
A is reflexive, so Y ∈ ref B. The functor E identifies endomorphism
algebras and preserves direct sums; therefore

End_A(A ⊕ X) ≅ End_B(E(A) ⊕ E(X))
              ≅ End_B(Y ⊕ B)
              ≅ End_B(B ⊕ Y)

as k-algebras. This proves condition 2.

Conversely, given the isomorphism in condition 2, apply the enlargement
lemma on both sides and transport modules along the algebra isomorphism:

ref A ≃ ref End_A(A ⊕ X) ≃ ref End_B(B ⊕ Y) ≃ ref B.

Thus conditions 1 and 2 are equivalent. Condition 2 supplies the two-step
connection in condition 3. Every step allowed in condition 3 preserves ref
by the lemma, so condition 3 implies condition 1 as well.

## Interpretation and limits

The witnesses are two individual finite-dimensional reflexive modules and
an isomorphism of their enlarged endomorphism algebras. Given module
presentations and the proposed algebra isomorphism, all requirements are
finite-dimensional algebraic checks. The theorem does not supply a uniform
bound on witness dimensions or a terminating search for a negative answer.

The equivalences asserted are k-linear equivalences of additive categories.
No chosen exact structure is part of the statement. In particular, the
proof does not assert preservation of ordinary module short exact sequences
between reflexives. Its kernel constructions take place in the ambient
module category; ref itself is not assumed to have kernels.

## Literature status

The unrestricted lemma and the common-enlargement formulation have a direct
proof above. Their exact published attribution and folklore status were not
established by the targeted source search in the owner conversation.
Failure to locate a reference is not evidence of novelty. No claim of a new
resolution of a literature conjecture is made.

Two relevant checked sources are:

- Norihiro Hanihara, *Reflexive modules and Auslander-type conditions*,
  arXiv:2412.19625v1 (27 December 2024), Section 5. In the versioned TeX,
  `references/items/arxiv/2412.19625v1/source/reflexive.tex`, lines 955–985
  contain the Morita theorem, reflexive-equivalence characterization, and
  the example A ↦ End_A(A ⊕ X). The example assumes the two-sided
  (2,2)-condition. Lines 1073–1083 discuss a broader categorical
  characterization. These passages do not state the unrestricted lemma.
  Public source: https://arxiv.org/abs/2412.19625v1.
- Osamu Iyama and Michael Wemyss, *Maximal Modifications and Auslander-Reiten
  Duality for Non-isolated Singularities*, arXiv:1007.1296v4, Section 2.2.
  In `references/items/arxiv/1007.1296v4/source/arxiv-source.tex`, lines
  444–446 define reflexivity over the commutative base ring; lines 628–645
  give the generator embedding and a reflexive-equivalence result under
  normal-domain and height-one-progenerator hypotheses. This convention
  does not identify that theorem with algebra-dual reflexivity for arbitrary
  finite-dimensional algebras. The passage cites Iyama–Reiten and
  Reiten–Van den Bergh for earlier results; their exact general scope was
  not checked here. Public source: https://arxiv.org/abs/1007.1296v4.

## Canonical implications

This supplies an algebra-operation characterization of k-linear reflexive
equivalence in the full finite-dimensional scope of the new thread.
The earlier conversational assessment that no such general criterion was
available is superseded by the direct proof. Literature attribution remains
unresolved independently of the mathematical argument.
