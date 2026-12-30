# Rigid perpendiculars and the two missing syzygies

Date: 2026-09-12T03:20:56+09:00
Agent: /root
Status: proved/agent; the full AUS-036 target remains unresolved

Use finite right modules over a finite-dimensional symmetric k-algebra
S, over an arbitrary field. Write D=Hom_k(−,k). All subcategories
are full, additive and summand-closed. For a subcategory X, the
notations X^⊥¹ and ^⊥¹X refer only to ambient Ext¹ vanishing.

The symmetric reduction makes the following situation sufficient
for the full AUS-036 question: R is functorially finite and rigid,
and proj S⊆R. Put

```text
B=R^⊥¹,
I=add({Ω³X : X∈R} ∪ proj S).
```

Syzygies are represented without projective summands.

**Theorem.** B is functorially finite and extension-closed, and

```text
P(B)=R,                 I(B)=I,
^⊥¹B=R,                B^⊥¹=I,
B=R^⊥¹=^⊥¹I.
```

Both cotorsion pairs (R,B) and (B,I) are complete. Here a
cotorsion pair (U,V) means U=^⊥¹V and V=U^⊥¹; completeness
means that every finite M has exact sequences
0→V_M→U_M→M→0 and 0→M→V^M→U^M→0 with the indicated
terms in U and V.

If X∈R is indecomposable and nonprojective, then

```text
X, Ω³X ∈ B,             ΩX, Ω²X ∉ B.                (1)
```

Consequently B is resolving, coresolving, kernel-closed, or
cokernel-closed only in the case R=proj S, when B=mod S.
In particular the perpendicular enlargement cannot put a
nontrivial rigid category into the resolving or CE scope.

This produces an extension-closed approximation category with
prescribed relative families from an arbitrary rigid approximation
category. It supplies no finite generator for R.

## The symmetric duality, with its shift checked

For finite U,V there is a natural isomorphism

```text
D Ext¹_S(U,V) ≅ stable Hom_S(V,Ω²U)
               ≅ Ext¹_S(V,Ω³U).                    (2)
```

One can verify the field scope directly. Choose a finite-term
projective resolution of U. Symmetry gives
D Hom_S(P,V)≅Hom_S(V,P) for each finite projective P, naturally
in P and V. Dualizing the cohomology complex for Ext¹(U,V)
therefore identifies it with

```text
ker[Hom(V,P₁)→Hom(V,P₀)] /
im[Hom(V,P₂)→Hom(V,P₁)].
```

The numerator is Hom(V,Ω²U). The denominator consists precisely
of maps factoring through projectives: every projective map into
Ω²U lifts along P₂→Ω²U. This gives the first isomorphism.
The sequence 0→Ω³U→P₂→Ω²U→0 and injectivity of P₂ give
the second. No algebraic-closure assumption enters this argument.

It follows at once that

```text
B=^⊥¹I.
```

Moreover I⊆B: apply (2) and stable shift invariance to get
Ext¹(R,Ω³R)≅D Ext¹(R,R)=0, with the ordered arguments
interchanged as in (2). Projectives are also in B. Clearly R⊆B.

The category I is rigid and functorially finite. Indeed the
stable image of R is functorially finite, Ω³ is an equivalence,
and lifting stable approximations after adding projectives gives
ordinary approximations. For a right approximation append a
projective cover of the target to absorb maps factoring through
projectives. Dually append an injective envelope for a left
approximation. The argument is given explicitly in the
[mixed-syzygy note](2026-09-12-025142-mixed-beilinson-syzygies-cannot-form-an-infinite-relative-family.md#approximation-properties-pass-through-the-stable-category).

## Exact sequences from the two outer categories

For every finite M, a right R-approximation p:R_M→M is epic,
because R contains the projectives. If K_M=ker p, then

```text
0→K_M→R_M→M→0,              K_M∈B.                 (3)
```

Indeed Hom(R,R_M)→Hom(R,M) is onto, while Ext¹(R,R_M)=0.
The long exact sequence gives Ext¹(R,K_M)=0. Minimality of
the approximation is unnecessary here.

Dually a left I-approximation M→I^M is monic, because I
contains the injectives. Its cokernel C^M lies in ^⊥¹I=B:

```text
0→M→I^M→C^M→0,              C^M∈B.                 (4)
```

This proves that B has enough relative projectives from R and
enough relative injectives from I. If M∈B is relatively projective,
(3) splits, so M∈R; if it is relatively injective, (4) splits,
so M∈I. The converse inclusions follow from the perpendicular
definitions. Hence P(B)=R and I(B)=I.

If M∈^⊥¹B, sequence (3) splits even without first assuming
M∈B; thus ^⊥¹B=R. Similarly, if M∈B^⊥¹, then R⊆B
implies M∈R^⊥¹=B, and (4) splits. Therefore B^⊥¹=I.

## Explicit approximations by the middle category

Extension closure of B follows from the long exact sequence
for Ext¹(R,−). We construct both approximations to verify
functorial finiteness and the remaining completeness sequences.

For a left B-approximation of M choose
0→M→J_M→Ω^(-1)M→0 with J_M projective-injective. Apply
(3) to Ω^(-1)M and form the pullback. Its middle term E has
exact sequences

```text
0→M→E→R_(Ω^(-1)M)→0,
0→K_(Ω^(-1)M)→E→J_M→0.
```

The second splits, so E∈B. The first and Ext¹(R,B)=0 show
that every map M→B' with B'∈B extends to E. Thus M→E
is a left B-approximation. Together with (3), this proves
completeness of (R,B).

For a right B-approximation choose
0→ΩM→P_M→M→0 and apply (4) to ΩM. The pushout has
exact sequences

```text
0→I^(ΩM)→E'→M→0,
0→P_M→E'→C^(ΩM)→0.
```

The second splits, so E'∈B. The first and Ext¹(B,I)=0 show
that E'→M is a right B-approximation. Together with (4), this
proves completeness of (B,I).

All these constructions use finite modules. In particular the
two approximation properties do not depend on closure under
infinite direct sums or on a large-module cotorsion theorem.

## The precise kernel and cokernel failures

For a nonprojective indecomposable X∈R, its stable endomorphism
ring is nonzero: otherwise its identity factors through a
projective and X itself is projective. Self-injectivity gives

```text
Ext¹_S(X,ΩX) ≅ stable End_S(X) ≠0,
Ext¹_S(X,Ω²X) ≅ D stable End_S(X) ≠0.                (5)
```

The first equality follows by applying Hom(X,−) to a projective
cover sequence. For the second, apply (2) with U=Ω^(-1)X
and V=X, and use
Ext¹(Ω^(-1)X,X)=stable End(Ω^(-1)X).
This proves the exclusions in (1); the inclusions were proved
above.

The two exact sequences

```text
0→ΩX→P₀→X→0,
0→Ω³X→P₂→Ω²X→0
```

now give explicit failures. In the first, P₀ and X lie in B
but the kernel does not. In the second, Ω³X and P₂ lie in B
but the cokernel does not. Thus even closure under kernels of
epimorphisms or under cokernels of monomorphisms fails. Since
B contains all projectives and injectives and is extension-closed,
it is neither resolving nor coresolving.

If R=proj S, its right perpendicular is all of mod S. This
also proves the converse in each closure assertion of the theorem.

## What the purity criterion actually supplies

Fazelpour–Nasr-Isfahani, *Finiteness and purity of subcategories
of the module categories*,
[arXiv:2203.03294v1](https://arxiv.org/abs/2203.03294v1),
`references/items/arxiv/2203.03294v1/source/arxiv-source.tex`,
lines 568–600, Theorem 3.1, applies to a covariantly finite
subcategory over a left Artinian ring whose simple covariant
functors are finitely presented. It equates finite type with
pure semisimplicity of its filtered-colimit closure. If the
subcategory contains the regular module, it also equates these
conditions with decomposition of every object of that closure
into indecomposables, not necessarily finite ones.

Apply the statement to S^op for the right-module convention.
The simple-functor hypothesis holds for R because ambient
left almost split maps followed by left R-approximations supply
left almost split maps in R, including at injectives. These
give the finite presentations of the simple covariant functors.
Thus the theorem's equivalences apply here. They do not prove
the decomposition or pure-semisimplicity condition. The resolving
results elsewhere in that source cannot be applied to B when
R has a nonprojective object, by (5).

This audit uses the exact local v1 source. It does not assume
that the later published version, under the title *Finiteness
and purity of contravariantly finite resolving subcategories of
the module categories*, is textually identical.

## Canonical implications

For the symmetric instances retaining the full AUS-036 question,
one can pass from a rigid approximation category R containing
proj S to B with exactly the same relative projectives and
the syzygy-equivalent relative injective family Ω³R, with the
projectives included. Both relative counts are equal, whether
finite or infinite. This is a structured enlargement, not a
finiteness theorem.

The missing kernel closure is now explicitly false for every
nontrivial such enlargement. The imported CE theorem and the
resolving purity criteria therefore cannot finish this route by
assuming that closure. The unresolved task remains finiteness of
R itself, or construction of an infinite R with both approximation
properties. No numerical computation or data output is involved.
