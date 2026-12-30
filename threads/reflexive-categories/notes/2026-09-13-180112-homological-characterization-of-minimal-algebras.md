# Homological characterization of minimal reflexive representatives

Date: 2026-09-13T18:01:12+09:00
Agent: /root
Status: proved/agent

The owner asks which algebras occur as the minimal representatives and
whether there is a simpler homological characterization. This note gives
equivalent formulations of the existing simple-module criterion, broad
sufficient classes, and limits on interpreting it as a dimension bound.
The reformulations are not claimed to be a new classification theorem.

## A formulation entirely in right modules

Let A be a basic finite-dimensional k-algebra and D=Hom_k(−,k). Write
DA for the dual of the left regular module, regarded as a right A-module.
For each right simple S, DS is the corresponding left simple. Exact
duality gives, for every j≥0,

Extʲ_{Aᵒᵖ}(DS,A) ≅ Extʲ_A(DA,S).

For j=1, this sends an extension of DS by A to its dual extension of
DA by S; the degree-zero assertion is ordinary duality on Hom spaces.
Thus the [minimal-representative theorem](2026-09-13-174422-minimal-reflexive-representative.md)
has the following reformulation:

A is minimal in its reflexive equivalence class
  ⇔ for every right simple S, at least one of
     Hom_A(S,A), Ext¹_A(S,A), Hom_A(DA,S), Ext¹_A(DA,S)
     is nonzero.

In particular the property detects every simple using low-degree Ext
in two directions. One must not silently require that the first two
groups alone detect all simples, nor replace the quantifier over simples
by an unsupported statement about arbitrary modules.

## First two terms of the resolutions

Take a minimal injective resolution and a minimal projective resolution
in mod A:

0 → A → I⁰ → I¹ → ⋯,
⋯ → P₁ → P₀ → DA → 0.

For every simple right module S and j=0,1, minimality gives

Extʲ_A(S,A) ≅ Hom_A(S,Iʲ),
Extʲ_A(DA,S) ≅ Hom_A(P_j,S).

Indeed, in a minimal injective resolution every socle is contained in
the kernel of the next differential, so applying Hom_A(S,−) gives
zero differentials. In a minimal projective resolution the differential
images lie in radicals, so applying Hom_A(−,S) also gives zero
differentials.

Consequently the vertices K(A) of the minimum are exactly the simple
isomorphism classes occurring in the semisimple module

soc(I⁰⊕I¹) ⊕ top(P₀⊕P₁).

Therefore A is minimal if and only if this semisimple module contains
every simple right A-module. Equivalently it is sincere. Taking the
socle and top is essential: sincerity of I⁰⊕I¹⊕P₀⊕P₁ itself would
not express the condition.

## Broad sufficient classes

Every right Kasch or left Kasch finite-dimensional algebra is minimal.
Here right Kasch means that every simple right module embeds in A;
then Hom_A(S,A) alone detects every right simple. The left-sided
argument is identical using the left simples.

The terminology is checked in Engin Büyükaşık, Christian Lomp, and
Haydar Baran Yurtsever, *Dual Kasch Rings*, arXiv:2205.08945v1,
`references/items/arxiv/2205.08945v1/source/arxiv-source.tex`, lines
79–99. Public source: https://arxiv.org/abs/2205.08945v1. The implication
to minimality here is our direct consequence, not an attribution to that
paper.

This includes all finite-dimensional local algebras: the nonzero socle
of the regular module contains the unique simple. It also includes all
finite products of local algebras, hence all finite-dimensional
commutative algebras. Self-injective finite-dimensional algebras are
Kasch since every indecomposable injective is projective, and its simple
socle therefore embeds in the regular module.

Every hereditary finite-dimensional algebra is minimal as well. For a
simple S, take 0→P₁→P₀→S→0. If Hom_A(S,A)=Ext¹_A(S,A)=0, then
dualizing makes P₀*→P₁* an isomorphism. Projective duality forces the
original map P₁→P₀ to be an isomorphism, contrary to S≠0.

These are sufficient classes, not an exhaustive classification by
familiar named classes.

## The degree-one terms and the absence of dimension bounds

Degree-zero detection alone is insufficient. For A=k(1→2→3), the
middle simple S₂ is neither a submodule of A nor a quotient of DA:
soc A consists of copies of S₃ and top DA of copies of S₁. But A
is hereditary and minimal. Explicitly, in
0→P₃→P₂→S₂→0, the map P₃→A into the summand P₃ does not extend
to P₂, since Hom_A(P₂,P₃)=0. Hence Ext¹_A(S₂,A)≠0.

Minimality imposes no finite bound on global or regular injective
dimension. Let A=k[x₁,...,x_r]/(x_i x_j), r≥2. It is local, hence
minimal. Its simple S=k has minimal resolution terms A^{r^n} in
degree n. The dual cochain differential from A^{r^n} to A^{r^{n+1}}
sends each coordinate a to (a x₁,...,a x_r). Its image has dimension
r^n and its kernel has dimension r^{n+1}. Thus

dim_k Extⁿ_A(k,A)=r^{n-1}(r²−1)>0 for every n≥1.

This proves both infinite global dimension and infinite injective
dimension of A; the algebra is commutative, so the side is immaterial.
These are symbolic calculations from the displayed minimal resolution,
not a computer census. In particular minimality does not imply the
Iwanaga–Gorenstein condition.

Even a fixed finite global dimension does not decide minimality. The
algebra k(1→2→3)/J² is minimal and has global dimension two, whereas
End_R(R⊕k), R=k[ε]/(ε²), is nonminimal and also has global dimension
two. The latter is the earlier five-dimensional example; its two
indecomposable projectives have lengths three and two, and its simples
have projective dimensions one and two. Its minimum is R.

## Canonical implications

The simple-module construction of the minimum can be read directly from
the socles and tops of four finite resolution terms, all in mod A.
Its exact statement remains the coverage condition above. A simpler
numerical homological characterization has not been established, and
the local examples rule out necessary finite global or injective
dimension bounds. This does not activate Questions 2 or 3.
