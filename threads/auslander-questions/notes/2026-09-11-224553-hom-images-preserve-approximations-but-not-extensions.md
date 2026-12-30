# Hom images preserve approximations but can lose extension closure

Date: 2026-09-11T22:45:53+09:00
Agent: /root

Evidence: proved/agent. This completes the approximation part of the
[relative-projective presentation construction](2026-09-11-222819-relative-projective-two-approximation-construction.md)
and gives an explicit failure of its proposed extension-closure step.
AUS-036 remains unresolved.

Use finite right modules over finite-dimensional algebras over an
arbitrary field k. Subcategories are full and additive. Write
D=Hom_k(−,k).

## Hom functors preserve both approximation properties

**Theorem.** Let P be any finite A-module, let Γ=End_A(P), and set
F=Hom_A(P,−). For any subcategory C⊆mod A:

1. If C is contravariantly finite, its essential image F(C) is
   contravariantly finite in mod Γ.
2. If C is covariantly finite, F(C) is covariantly finite in mod Γ.

Neither extension closure, P∈C, rigidity, nor full faithfulness is
required. Taking the additive summand closure of the image preserves
these conclusions. The case P=0 is trivial.

**Proof of (1).** Work with a small skeleton of C. Let fp(C) denote
the category of finitely presented contravariant k-linear functors
on C, with values in finite-dimensional k-vector spaces. A functor
is finitely presented if it has a presentation

```
C(−,C₁) → C(−,C₀) → H → 0.
```

We first record two consequences of contravariant finiteness.

For any M∈mod A, the restricted representable
R_M=Hom_A(−,M)|_C is finitely presented. Indeed, take a right
C-approximation C₀→M, and then a right C-approximation
C₁→ker(C₀→M). Their composite gives the required presentation
of R_M. The approximation C₀→M need not be epic.

Also C has weak kernels: a right C-approximation of the ambient
kernel of a morphism C₁→C₀ supplies a weak kernel in C. Consequently
fp(C) is closed under kernels and cokernels in the ambient functor
category. This is the standard weak-kernel criterion; a checked
primary-source proof is identified below.

For N∈mod Γ consider the functor

```
H_N(X)=Hom_Γ(FX,N),       X∈C.
```

We show H_N∈fp(C). For the injective cogenerator DΓ there is a
natural isomorphism H_{DΓ}=D Hom_A(P,−)|_C. Choose a finite
projective presentation Q₁→Q₀→P→0 over A. Dualizing the induced
Hom sequence and using the Nakayama isomorphisms gives

```
R_{νQ₁} → R_{νQ₀} → H_{DΓ} → 0,
νQ_i = D Hom_A(Q_i,A).
```

The two restricted representables are finitely presented by the
preceding paragraph, so H_{DΓ} is finitely presented. The same
holds for H_I whenever I is a finite injective Γ-module, since
I∈add(DΓ).

Take a finite injective copresentation 0→N→I₀→I₁. Left
exactness of Hom_Γ(FX,−), pointwise on C, identifies H_N with
the kernel of H_{I₀}→H_{I₁}. Thus H_N is finitely presented.

Choose an epimorphism C(−,C_N)→H_N. By Yoneda it is induced
by a map u:F(C_N)→N, and its value on f:X→C_N is uF(f).
Surjectivity at every X∈C says that every map FX→N factors
through u. Therefore u is a right F(C)-approximation. ∎

**Proof of (2).** For V∈mod Γ take a left C-approximation
V⊗_Γ P→C_V. Under tensor–Hom adjunction its adjoint
V→F(C_V) is a left F(C)-approximation. Tensor need not be
exact. ∎

For either assertion, a map involving a direct summand of an
image object can first be extended using its splitting and then
factored through the same approximation. This proves the
summand-closure assertion.

For the functor in the preceding construction, full faithfulness
already makes its image summand-closed. Hence the full AUS-036
hypotheses give a functorially finite image containing proj Γ.
Contravariant finiteness in that target is no longer an open step.

## The image can fail to be extension-closed

We now test the actual two *minimal* approximations, rather than an
arbitrary choice of a finite relative projective.

Let A be the bound-quiver algebra

```
       x
       ↻
       1 ──a──→ 2,       x³=0,       xa=0.
```

Paths multiply in travel order. A has basis e₁,x,x²,a,e₂ and
dimension five. A right module consists of spaces at the two
vertices, an operator x on the first, and an arrow map a from the
first to the second, with a∘x=0 and x³=0.

Put B=k[x]/(x³). The indecomposable projectives and one further
module are

```
P₁=e₁A:       B ──quotient──→ k,
P₂=e₂A:       0 ────────────→ k,
U=P₁/xP₁:    k ─────id─────→ k.
```

The loop acts by multiplication by x on B and by zero on U.
Set C=add(P₁⊕U).

**C is rigid.** The projective presentation
0→K→P₁→U→0 has K=xB at vertex 1 and zero at vertex 2.
An A-map from K to U must have image in the kernel of U's arrow,
so Hom_A(K,U)=0. An A-map K→P₁ is determined by the image
of x, which can be any element of xB. All such maps extend to
endomorphisms of P₁, since multiplication by r∈B sends x to rx.
Consequently

```
Ext¹_A(U,U)=0,       Ext¹_A(U,P₁)=0.
```

The other two Ext groups vanish because P₁ is projective. Thus
C is extension-closed with split inherited exact structure. It is
functorially finite because it is the additive closure of one
finite module. P₁ and U are indecomposable, with endomorphism
rings B and k, so C has exactly two relative projectives and two
relative injectives. This is not a counterexample to AUS-036.

**First minimal approximation.** Let i:P₂→P₁ be the inclusion
at vertex 2. A minimal left C-approximation is

```
a₀:A=P₁⊕P₂ → G=P₁⊕P₁,       a₀=diag(1,i).
```

Every map from P₁ to C factors through the first component. The
maps P₂→P₁ are scalar multiples of i, and every map P₂→U
factors through i followed by P₁→U. This proves approximation.
If an endomorphism v of G satisfies va₀=a₀, its first column
is (1,0), and its second diagonal entry has constant coefficient
one in B. That entry is a unit, so v is invertible. This proves
minimality.

**Second minimal approximation.** The cokernel Z of a₀ is
(B→0). A minimal left C-approximation b:Z→H=P₁ sends
1 to x at vertex 1. Indeed Hom_A(Z,U)=0, whereas maps Z→P₁
have image in xB and all factor through b. If rb=b for r∈B,
then (r−1)x=0, so r=1+cx² is a unit. Thus b is minimal.

The presentation module from the construction is therefore
P=G⊕H=P₁³. Its endomorphism algebra is M₃(B). Under the
usual Morita equivalence with mod B, the presentation functor
becomes Hom_A(P₁,−), and its image is

```
add(B⊕S),       S=B/(x).
```

This image is not extension-closed: the nonsplit exact sequence

```
0 → S → B/(x²) → S → 0
```

has its middle term outside add(B⊕S). The middle term is
indecomposable of length two, whereas the two indicated
indecomposables have lengths three and one. In particular the
original rigid module U has a nonrigid image:

```
Ext¹_A(U,U)=0,       Ext¹_B(S,S)=k.
```

These assertions hold over every field, including F₂.

## The Tor defect is nonzero in this example

Under the same Morita equivalence, use P₁ as a B–A bimodule.
The standard resolution of S over B alternates multiplication
by x and x². Its tensor product with P₁ is exact at vertex 1
in degree one, since that component of P₁ is the regular B-module.
At vertex 2 both differentials are zero and the component is k.
Hence

```
Tor¹_B(S,P₁) ≅ P₂,       Hom_A(P₂,U) ≅ k.
```

The comparison sequence in the preceding note therefore has
nonzero defect already for X=Y=U. Its map
Ext¹_B(S,S)→Hom_A(P₂,U) is an isomorphism: it is injective
by Ext¹_A(U,U)=0, and both spaces have dimension one.
The required vanishing is thus false in general, rather than
merely unsupported by the current argument.

## Source check

The approximation-transport proof above is an agent argument. Its
functor-category ingredient is checked in Haruhisa Enomoto,
*Classifying exact categories via Wakamatsu tilting*, J. Algebra
485 (2017), 1–44, DOI 10.1016/j.jalgebra.2017.04.024,
[arXiv:1610.07589v3](https://arxiv.org/abs/1610.07589v3).
The local versioned TeX, `references/items/arxiv/1610.07589v3/source/arxiv-source.tex`,
lines 407–418, Proposition `wk`, proves that weak kernels make
the finitely presented functors an abelian category, with kernels
and cokernels inherited from all functors. This matches the
skeletally small additive category used here. It is not a source
claim for the new example or for a resolution of AUS-036.

## Canonical implications

Hom(P,−) in the imported construction preserves functorial
finiteness. Its exact fully faithful image need not be
extension-closed, and relative Ext-projectives need not map to
relative Ext-projectives. The explicit five-dimensional example
exhibits both failures for the actual minimal construction.
A general transfer to the target module category needs a different
argument addressing these failures. All results here are symbolic
proofs; no numerical computation or data output was produced.
