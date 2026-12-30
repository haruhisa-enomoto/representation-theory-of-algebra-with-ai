# AUS-036 reduces to projective and dominant dimension exactly two

Date: 2026-09-12T02:32:11+09:00
Agent: /root
Status: proved/agent; equivalent-strength reductions, not a resolution

Fix an arbitrary field k and use finite right modules. Subcategories
are full, additive and summand-closed. Rigidity means vanishing of
ambient Ext¹ on every ordered pair. The dominant dimension of a
module is the number of initial projective terms in its minimal
injective coresolution; projective-injective modules have infinite
dominant dimension.

## The remaining question can be placed in one homological stratum

**Theorem.** Over each field, the full AUS-036 assertion is
equivalent to each of the following restricted assertions.

1. Both relative families are finite for functorially finite
   extension-closed subcategories containing the projectives over
   connected elementary symmetric algebras with three simples,
   Loewy length four, and representation dimension exactly four.
2. Every functorially finite rigid subcategory has finite type over
   a connected elementary algebra Λ with twelve simples,
   gl.dim Λ=4 and domdim Λ≥2, when every indecomposable in the
   subcategory has projective dimension two and dominant dimension
   two.

In (2), it is enough to consider the explicit endomorphism algebras
Λ constructed below from the four radical quotients of an algebra
in (1). The theorem does not construct an infinite subcategory
satisfying the approximation hypotheses.

## An algebra of representation dimension exactly four for every input

Let A be a nonzero finite-dimensional algebra, with d=dim_k A.
Fix the 15-dimensional Beilinson algebra B used in Claim 28,
on the right-module convention. It has indecomposable modules
P_m, m≥0, which are pairwise Ext¹-orthogonal over every field.
The every-field statement is in the
[field-extension note](2026-09-11-220120-field-extensions-and-beilinson-obstructions.md).
Only its finite subfamilies are used here.

Put D₀=A×B and form the three-layer algebra

```text
T₀ = [ k·1_D₀    D₀       D₀  ]
     [    0     k·1_D₀    D₀  ]
     [    0        0     k·1_D₀],       S=T(T₀)=T₀⊕D T₀.
```

The symbol D in D T₀ means Hom_k(−,k); D₀ is the product
algebra. Multiplication in T₀ is matrix multiplication. By the
[symmetric reduction](2026-09-12-012813-symmetric-three-simple-reduction-preserves-relative-families.md),
the functor H:mod D₀→mod S obtained by M↦M³ and inflation
is exact, fully faithful, has wide image and both finite-module
adjoints, and preserves Ext¹. The algebra S is connected,
elementary and symmetric, and

```text
dim_k S=96+6d,       S/rad S=k³,       Loewy length(S)=4.
```

Inclusion M↦(M,0) of mod A in mod D₀ has the same properties.
For any AUS-036 category C⊆mod A, therefore,

```text
C_S=add({H(M,0):M∈C} ∪ proj S)
```

satisfies all its hypotheses. Its relative projective and injective
counts are respectively those of C plus three, by the exact
family formulas in the symmetric reduction.

The self-injective Loewy bound gives repdim S≤4. For the reverse
inequality, the modules H(0,P_0),…,H(0,P_(r−1)) form a rigid
family of r distinct indecomposables for every r. If repdim S≤3,
Claim 40 would give a fixed finite bound on all such families,
a contradiction. Consequently

```text
repdim S=4.
```

This proves an explicit transfer for every input algebra, including
ones whose own AUS-036 instance is already settled. It is stronger
than observing that a hypothetical counterexample in the earlier
Loewy-four reduction cannot have representation dimension at most
three. No upper bound on repdim A is assumed.

## A specified generator with twelve indecomposable summands

Write J=rad S. Every indecomposable projective e_iS, i=0,1,2,
has Loewy length four. One can check all three at once. In T₀
put x=1_D₀ E₀₁ and y=1_D₀ E₁₂, and choose
f∈e₂(D T₀)e₀ with f(1_D₀ E₀₂)=1. Then

```text
xyf ∈ e₀J³e₀,       yfx ∈ e₁J³e₁,       fxy ∈ e₂J³e₂
```

are nonzero: evaluating their functional components at the
corresponding e_i gives one. The vanishing J⁴=0 was checked in
the symmetric reduction.

Define the finite generator-cogenerator

```text
G = S/J ⊕ S/J² ⊕ S/J³ ⊕ S,       Λ=End_S(G).
```

The twelve summands e_iS/e_iJ^j, i=0,1,2 and 1≤j≤4,
are indecomposable because each has simple top. Their tops
distinguish i, and their Loewy lengths distinguish j. Thus G is
basic with |G|=12. Each summand's endomorphism division quotient
is k, so Λ is elementary with twelve simples. It is connected:
the projective summands already form a connected endomorphism
algebra S, and the quotient maps connect every other summand
to its projective.

The Auslander–Dlab–Ringel bound in the checked Iyama source below
gives gl.dim Λ≤4 for this specific G. Since G is a
generator-cogenerator and repdim S=4, equality holds:

```text
gl.dim Λ=4.
```

For F=Hom_S(G,−), the module FS is projective-injective over Λ.
Projectivity follows from S∈add G. For injectivity, symmetry gives

```text
FS ≅ Hom_S(G,DS) ≅ DG.
```

As in Claim 40, G is a projective left Λ-module because S is
an actual summand of G. Thus DG is an injective right Λ-module.

Applying F to an injective copresentation of G over S supplies
the first two projective-injective terms of a copresentation of
FG=Λ. Hence domdim Λ≥2. The same argument for any finite
S-module X gives

```text
domdim_Λ FX≥2,       pd_Λ FX≤2.                           (1)
```

For the projective-dimension statement, FX is a second syzygy
over an algebra of global dimension four. For the dominant-
dimension statement, the first two terms are in add(FS).
Passing to a minimal injective coresolution preserves their
projective-injective property.

## Transfer the rigid family

By Claim 37, failure of either part of AUS-036 supplies an
infinite functorially finite rigid subcategory R⊆mod A. Form

```text
R_S=add({H(X,0):X∈R} ∪ proj S),       U=F(R_S).
```

The first category is rigid and functorially finite, with three
additional indecomposable classes. Claim 40's generator-Hom
argument shows that F is fully faithful and injects Ext¹_Λ into
Ext¹_S. Hence U is rigid and remains infinite. Claim 32 proves
both approximation properties for U; full faithfulness and
idempotent splitting make the image summand-closed. All its
objects satisfy (1).

The subcategory of U whose objects have projective dimension at
most one is rigid, and the partial-tilting bound from Claim 40,
now applied to the regular generator Λ, limits its indecomposable
classes to twelve. Let W be their basic direct sum.

Delete these finitely many indecomposables from U, and let U'
be the additive closure of the remaining indecomposables. The
finite-deletion lemma below shows that U' is still functorially
finite. It is infinite and rigid. Every indecomposable X∈U' has
pd X=2 by (1).

Such an X cannot have dominant dimension at least three: that
would make X a third syzygy over Λ, so gl.dim Λ=4 would imply
pd X≤1. Therefore every indecomposable of U' has

```text
(pd_Λ X, domdim_Λ X)=(2,2).
```

This proves that a counterexample to the full problem produces
one in assertion (2). Conversely, an infinite functorially finite
rigid U' in (2) is itself extension-closed, with both relative
families equal to U', and therefore refutes AUS-036. This proves
the equivalence. The same reasoning proves assertion (1), using
the preceding exact relative-family transfer.

## Deleting finitely many indecomposables preserves approximations

**Lemma.** Let U⊆mod Λ be functorially finite. Let W be a finite
basic object of U, and let U' be the additive closure of the
indecomposables of U that are not summands of W. Then U' is
functorially finite.

**Proof.** For each indecomposable W_i of W, choose a right
almost split morphism a_i:V_i→W_i in U. It exists without
assuming that W_i is nonprojective: take the ambient right
almost split map (rad W_i→W_i in the projective case) and
precompose with a right U-approximation of its domain. This
composite need not be minimal, but it is not a retraction and
factors every nonretraction from U to W_i.

Decompose V_i=V_i'⊕V_i'' with V_i'∈U' and V_i''∈add W.
Every component of a_i between summands of W belongs to the
radical of End_Λ(W). Choose n with rad(End_Λ(W))^n=0.

For Y∈U', every map Y→W_i is a nonretraction and factors
through a_i. Factor its components landing in V_i'' once more
through the corresponding a_j, and repeat. After n stages,
every branch that has stayed in add W has zero composite by
radical nilpotence. The remaining branches factor through the
finitely many V_j' that occur in this finite expansion. Their
combined map to W_i is a right U'-approximation of W_i.

For any M∈mod Λ, take a right U-approximation V→M and
replace the add W summands of V by these right U'-approximations.
The result is a right U'-approximation of M. The dual argument,
using ambient left almost split maps and left U-approximations,
proves covariant finiteness. ∎

## Checked source for the upper bound

Osamu Iyama, *Rejective subcategories of artin algebras and orders*,
[arXiv:math/0311281v1](https://arxiv.org/abs/math/0311281v1), is
already in the repository. The source
`references/items/arxiv/math-0311281v1/source/arxiv-source.tex`
at lines 745–762 contains Theorem 2.2.2 and Example 2.2.3(1).
For an Artin algebra S with J^L=0, the example explicitly gives

```text
gl.dim End_S(⊕_(j=1)^L S/J^j) ≤ L.
```

Its use of a total rejective chain is part of the stated proof;
quasi-heredity alone would give a weaker bound. Example 4.1.4(1),
lines 1118–1121, states the resulting self-injective Loewy bound.
The source uses left modules; applying it to S^op gives the
right-module construction above. No splitting or field restriction
is added. The same explicit bound appears in Iyama's
*Representation Dimension and Solomon Zeta Function*,
arXiv:math/0308010v2, `arxiv-source.tex`, lines 609–611 and 671.

For comparison, Changchang Xi, *On the Representation Dimension
of Finite Dimensional Algebras*, Journal of Algebra 226 (2000),
332–346, Lemma 2.3(2), printed page 334, states
repdim S≤LL(S) for nonsemisimple self-injective S. Its existing
Benson derivative is
`references/derived/text/xi-representation-dimension-2000.txt`,
lines 107–117. The statement was visually checked using a page
rendered by `tools/render_pdf_pages.py` under
`references/derived/pages/xi-selfinjective-loewy-bound/`; metadata
was refreshed with the repository helper.

The retyped 1971 Auslander notes in the repository display the
weaker bound L+1 at text lines 3370–3379. That passage alone
would only give five here. The exact four used in this note is
supported by the explicit Iyama theorem and example just checked,
not by silently changing that older passage.

## Canonical implications

Claim 34 gains the restriction to representation dimension exactly
four and the explicit dimension 96+6d transfer. Claim 41 records
the twelve-simple endomorphism-algebra reduction to the exact
(pd,domdim)=(2,2) stratum.

The remaining task is to prove that a functorially finite rigid
category in this stratum is finite, or construct an infinite one.
The transfer supplies neither. In particular the finite-deletion
lemma preserves an already available approximation property; it
does not repair the known non-functorially-finite infinite unions.
No numerical computation, data output, owner check, independent
review or novelty claim is part of this checkpoint.
