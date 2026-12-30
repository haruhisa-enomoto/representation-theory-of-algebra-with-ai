# Additive recognition and the completeness gap

Date: 2026-09-13T19:55:21+09:00
Agent: /root
Status: proved/agent for the proposition and obstruction; recognition questions remain open

The owner asks whether a useful intrinsic characterization of reflexive
categories is plausible, or whether an additive formulation would merely
restate reflexivity. The following elementary proposition separates an
embedding criterion from recognition of the whole reflexive category.
No claim of literature novelty is made.

## Two-sided finite presentations

Let C be an essentially small, Hom-finite, idempotent complete k-linear
additive category, and fix G in C. All endomorphism rings multiply by
composition, and modules are right modules. Consider these two conditions:

(P) Every X admits a diagram G₁ → G₀ → X, with Gᵢ in add G, in which
the second map is a categorical cokernel of the first and

    C(G,G₁) → C(G,G₀) → C(G,X) → 0

is exact.

(I) Every X admits a diagram X → G⁰ → G¹, with Gⁱ in add G, in which
the first map is a categorical kernel of the second and

    C(G¹,G) → C(G⁰,G) → C(X,G) → 0

is exact.

The diagrams in (P) and (I) may be different. These conditions assert
existence only of the displayed kernels and cokernels, not all kernels
and cokernels in C. Exactness here is ordinary exactness of vector spaces,
equivalently of the corresponding modules over End_C(G).

**Proposition.** Conditions (P) and (I) hold if and only if, for
A=End_C(G), the functor H=C(G,−) is fully faithful with image a full
subcategory of ref A containing proj A. Its image is closed under finite
sums and summands. Equivalently, these conditions characterize pairs
(C,G) realized as an intermediate category proj A ⊆ C ⊆ ref A with G
corresponding to A.

**Proof.** First assume (P). The functor H is faithful: for a morphism
f:X→Y with Hf=0, take the cokernel map q:G₀→X in (P). Then fq=0
because H detects maps out of add G. Since q is an epimorphism, f=0.

To prove fullness, let α:HX→HY be A-linear. The map αHq:HG₀→HY
comes from a morphism b:G₀→Y, by the elementary Yoneda identification
on add G. If d:G₁→G₀ is the first map of the diagram, then H(bd)=0,
so bd=0. The categorical cokernel produces f:X→Y with fq=b.
Since Hq is surjective, Hf=α. Thus H is fully faithful. Notice that
this proof uses no global existence of kernels or cokernels.

Apply the same argument to Cᵒᵖ using (I). It shows that the contravariant
functor K=C(−,G) to finite left A-modules is fully faithful. Fullness on
the two sides identifies the composition pairings with isomorphisms

    C(X,G) ≅ Hom_A(HX,A),
    C(G,X) ≅ Hom_{Aᵒᵖ}(KX,A).

Their composite is the evaluation map HX→(HX)**, which is therefore
an isomorphism. Hence HX is reflexive. Also H identifies add G with
proj A; idempotent completeness of C gives closure of its image under
summands.

Conversely suppose C is a full summand-closed subcategory between proj A
and ref A, and G=A. For X in C, an ordinary finite projective
presentation P₁→P₀→X→0 supplies (P). Its cokernel is a categorical
cokernel in C because C is full and contains X. A finite projective
presentation Q₁→Q₀→X*→0 on the left, dualized and using X≅X**,
supplies a categorical kernel diagram X→Q₀*→Q₁*. Dualizing the maps
back identifies the required Hom sequence with the original projective
presentation of X*, so (I) holds. Transport along an equivalence gives
the general converse. ∎

## A small obstruction to reflexive realizability

**Proposition.** For R=k[ε]/(ε²), the category proj R is not equivalent
to ref B for any finite-dimensional k-algebra B.

**Proof.** The category proj R has exactly one indecomposable object up
to isomorphism, namely R. If an equivalence proj R≃ref B existed, the
inverse image of B would be R^m for some m≥1. Taking endomorphism rings
would give B≅M_m(R). Morita invariance of reflexivity would then give
ref B≃ref R. But both R and its simple module k are reflexive,
nonisomorphic indecomposable R-modules, a contradiction. Reflexivity of
k also follows directly from Hom_R(k,R)=kε and its evaluation map;
one can alternatively use that R is self-injective. ∎

The category proj R satisfies (P) and (I) with G=R, using the trivial
identity presentations. It is also Hom-finite, idempotent complete,
admits the split exact structure, and, because R is commutative, has
the usual duality on projectives. Thus these familiar properties and
the two-sided presentation conditions do not force reflexive realizability.

## What remains to be characterized

The proposition provides a purely additive way to recognize an embedding
into ref A. It does not identify which intermediate categories contain
every reflexive A-module. A useful recognition theorem still needs a
categorical completion condition that forces the missing objects, without
simply demanding that the image equal ref A or requiring all kernels.
The latter requirement would exclude general reflexive categories.

There is an existing formal framework: the finite-dimensional part of
the Vect_k-enriched Isbell reflexive completion of proj A is ref A.
The exact specialization and its source are recorded in the
[Isbell comparison](2026-09-13-185347-obstructions-to-categorical-degree-generalizations.md#isbell-conjugacy-explains-the-existing-reflexive-category).
This interpretation alone does not supply the desired simple diagram or
homological axioms. No unenriched completion theorem is transferred to
the enriched setting without checking its hypotheses.

Hanihara's *Reflexive modules and Auslander-type conditions*,
arXiv:2412.19625v1, makes the general recognition question explicit in
Remark 6.10. The local source is
`references/items/arxiv/2412.19625v1/source/reflexive.tex`, lines
1073–1083. Theorems 3.8 and 6.2 characterize the quasi-abelian setting
and its realization using generator-cogenerators (lines 430–433 and
955–959). These source statements do not settle the arbitrary additive
recognition problem.

## Canonical implications

There is now an elementary intrinsic criterion for realizing a pair
(C,G) as a full intermediate category between projectives and reflexives.
Recognition of the whole reflexive category remains open in this thread;
the obstruction above demonstrates that the completeness requirement is
substantive even for categories with one indecomposable. This is a bounded
observation supporting the owner's question, not a new research campaign.
