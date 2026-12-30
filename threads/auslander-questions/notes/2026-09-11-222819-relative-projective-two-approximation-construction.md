# Relative projectives in the two-approximation construction

Date: 2026-09-11T22:28:19+09:00
Agent: /root

Evidence: proved/agent. This strengthens the general part of the
[imported construction](2026-09-11-221648-imported-ce-finiteness-and-two-approximation-method.md).
It does not resolve AUS-036. In particular, the finite module below
need not contain all relative projectives as summands.

Subsequent result: [approximation transport and an explicit extension
defect](2026-09-11-224553-hom-images-preserve-approximations-but-not-extensions.md)
proves contravariant finiteness of the image when C is
contravariantly finite. It also shows that extension closure of the
image and vanishing of the Tor–Hom term can fail for this actual
minimal construction. The open qualifications below record the
state at this note's original checkpoint.

Let A be a finite-dimensional algebra over any field k. Use finite
right modules. Let C⊆mod A be full, additive, summand-closed,
extension-closed and covariantly finite. Relative projectivity means
Ext¹_A(P,C)=0. The standard approximation theorem gives enough
relative projectives, as proved and sourced in the earlier notes.

## Minimal approximations of left Ext-orthogonal modules

**Lemma.** If Ext¹_A(Z,C)=0 and b:Z→H is a minimal left
C-approximation, then H is relatively projective in C. The module
Z need not belong to C.

**Proof.** Choose a relative projective deflation d:Q→H with
kernel K∈C. The map b lifts to ℓ:Z→Q since Ext¹_A(Z,K)=0.
Because Q∈C and b is a left approximation, ℓ=t b for some
t:H→Q. Hence dtb=b. Minimality of b makes dt an automorphism,
so d has the section t(dt)⁻¹. Thus H is a summand of the relative
projective Q and is relatively projective itself. ∎

**Lemma.** Suppose a:Y→G is a left C-approximation and G∈P(C).
Then Z=coker a satisfies Ext¹_A(Z,C)=0.

**Proof.** Put L=im a. For any X∈C and any map v:L→X,
the composite Y→L→X factors through a, say as w a with
w:G→X. Since Y→L is epic, w restricts to v on L. Thus
Hom_A(G,X)→Hom_A(L,X) is surjective. Apply Hom_A(−,X) to
0→L→G→Z→0. The surjectivity just proved and
Ext¹_A(G,X)=0 imply Ext¹_A(Z,X)=0. ∎

## A finite relatively projective module represents C exactly

Choose minimal left C-approximations

```
a:A→G,       b:Z→H,       Z=coker a,
P=G⊕H,       Γ=End_A(P).
```

**Theorem.** The modules G,H and P are relatively projective in C.
For every X∈C, evaluation gives an isomorphism

```
Hom_A(P,X)⊗_Γ P  ≅  X.
```

The functor F=Hom_A(P,−):C→mod Γ is fully faithful and sends
every inherited short exact sequence in C to a short exact
sequence of Γ-modules. In particular C⊆Cok P, and F(P)=Γ.
For X,Y∈C, applying F gives an injective map

```
Ext¹_A(X,Y) → Ext¹_Γ(FX,FY).
```

**Proof.** Since A is projective, the first lemma applies to a
and gives G∈P(C). The second lemma then gives Ext¹_A(Z,C)=0;
applying the first lemma to b gives H∈P(C).

The evaluation isomorphism, full faithfulness and finite cokernel
presentations now follow from the imported two-approximation lemma,
which uses covariance alone. Its explicit tensor inverse applies to
these minimal choices of a and b without change.

Because P∈P(C), applying Hom_A(P,−) to a short exact sequence
with all three terms in C is exact also at the right end. This
proves the exactness assertion. Finally, an A-extension of X by Y
has middle term in C, by extension closure. If its image under F
splits, the section is the image of a morphism in C by full
faithfulness, and that morphism splits the original extension.
Thus the induced map on Ext¹ has zero kernel. ∎

No cokernel closure, representation-finiteness, global-dimension
bound or restriction on k is used. If C=0, take P=0 and omit
the nonzero endomorphism-algebra notation.

By duality, if C is contravariantly finite and extension-closed,
take minimal right C-approximations J₀→D_k A and
J₁→ker(J₀→D_k A). Then J=J₀⊕J₁ is relatively injective,
and Hom_A(−,J) is fully faithful and exact on C, viewed as a
contravariant functor to finite left End_A(J)-modules. Thus both
finite functors are available under the full AUS-036 hypotheses.

## Why this still does not give all relative projectives

The new conclusion is that the presentation module P itself is
relatively projective, not that P(C)=add P. Presentations in
Cok P need not have their kernel in C, so their final epimorphisms
onto relative projectives need not split.

This distinction occurs for the actual minimal construction. In the
five-dimensional example from the
[first note](2026-09-11-212236-relative-projective-finiteness-and-two-layer-rigidity.md#an-explicit-failure-of-the-finite-cover-shortcut),
C=add(A⊕S₁) is rigid and functorially finite. Choose a=1_A;
it is a minimal left C-approximation. Then Z=H=0 and P=A,
so F is the identity under the usual endomorphism-algebra
identification. Nevertheless S₁ is a relative projective of C
and is not an ordinary projective A-module. There are four
relative projectives but only three indecomposable summands of P.

Thus even a fully faithful exact functor to finite modules whose
image contains every ordinary projective does not identify the
relative projectives with the ordinary projectives of that ambient
module category. The example is a failure of this proposed proof
step, not a counterexample to finiteness.

There is a further unproved step in using the target category for
a general reduction. The theorem does not show that F(C) is
extension-closed in mod Γ, or that the displayed Ext¹ injection
is surjective. It does not establish functorial finiteness of F(C)
in mod Γ; covariant finiteness alone does follow, as proved below.
Consequently it cannot yet transfer AUS-036 to that
ambient category with all hypotheses preserved. Exactness here
means preservation of the given conflations; no equivalence with
the entire inherited exact structure on F(C) is asserted.

## Covariance and the precise extension comparison

The essential image F(C), taken closed under isomorphisms, is
additive and summand-closed by full faithfulness. It contains
proj Γ since F(P)=Γ. It is covariantly finite in mod Γ:
for a finite Γ-module V, take a left C-approximation
V⊗_Γ P→C_V. By tensor–Hom adjunction, its adjoint V→F(C_V)
is a left F(C)-approximation. This argument does not require
tensor to be exact.

For X,Y∈C put T_X=Tor¹_Γ(FX,P). There is an exact sequence

```
0 → Ext¹_A(X,Y) → Ext¹_Γ(FX,FY)
  → Hom_A(T_X,Y) → Ext²_A(X,Y).
```

No surjectivity at the last term is asserted. Here is an elementary
derivation. Choose 0→K→Q₀→FX→0 with Q₀ finite Γ-projective.
Tensoring, and using FX⊗P≅X, gives

```
0 → T_X → K⊗P → Q₀⊗P → X → 0.
```

Write E=Q₀⊗P∈add P and L=ker(E→X). Then
0→T_X→K⊗P→L→0 is exact. Since Ext¹_A(E,Y)=0, the usual
extension presentation gives

```
Ext¹_A(X,Y) = coker[Hom_A(E,Y)→Hom_A(L,Y)],
Ext¹_Γ(FX,FY) = coker[Hom_A(E,Y)→Hom_A(K⊗P,Y)].
```

The second equality is tensor–Hom adjunction applied to the
Γ-projective presentation. The map from Hom_A(E,Y) in the
second line factors through Hom_A(L,Y). Applying Hom_A(−,Y)
to 0→T_X→K⊗P→L→0 and taking these cokernels therefore
gives exactness through Hom_A(T_X,Y), with next target
Ext¹_A(L,Y). The sequence 0→L→E→X→0 embeds that group
in Ext²_A(X,Y), again because Ext¹_A(E,Y)=0. This proves the
displayed sequence. Its first map agrees with applying F to an
A-extension, by the lifting description of extension classes.

In particular, if Hom_A(T_X,Y)=0 for all X,Y∈C (in particular
if T_X=0 for all X∈C), then the Ext¹ comparison is an isomorphism.
Every Γ-extension of FX by FY is then isomorphic to the image
of an A-extension with middle term in C. Hence F(C) is
extension-closed in this conditional case. No such vanishing is
proved in the general AUS-036 setting.

Even the Tor vanishing does not imply that all relative projectives
are summands of P: in the example P=A above, tensor is exact and
all these Tor groups are zero, but S₁ remains an additional relative
projective of C. Contravariant finiteness in the target and exhaustion
of relative projectives remain separate issues.

## Canonical implications

For extension-closed C, strengthen the earlier import's finite
presentation tool by choosing minimal approximations: P is
relatively projective and Hom_A(P,−) is exact as well as fully
faithful. Dually a finite relatively injective module gives an
exact fully faithful contravariant functor. The earlier warning
about lack of exactness remains appropriate for merely covariantly
finite subcategories without extension closure, but is no longer
the gap in AUS-036. The remaining questions concern exhaustion
of relative objects and extensions and approximations in the image.
There is no full resolution, numerical computation or data output.
