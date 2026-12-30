# The fixed kernel category and ordinary gluing

Date: 2026-11-01T19:24:36+09:00
Agent: Codex
Status: proved/agent; constructing-agent proofs, not independently audited
or owner-checked. Classical recollement and tilting mechanisms are compared
in §6. No novelty or new computational claim.

The homological localization from Claim 112 has a fixed hereditary kernel
category as well as a fixed normed target. Both sides of its bounded
derived decomposition therefore admit normed bases and depend only on
the corner dimensions of the input. The localization cokernel is an
explicit injective cogenerator of the kernel's hereditary heart.

There is also a classical tilting module which replaces the derived
gluing by an ordinary triangular algebra. The varying multiplication
remains in how its fixed bimodule is attached to the localized algebra.
No normed-basis criterion for that gluing is proved. The original module
heart must be retained: normedness is not derived invariant.

## 1. The cokernels of the maps being inverted

Use H,C=C(A),L,D=D(A),Σ,σᵢ,τⱼ from
[the fixed localization note](2026-11-01-191525-fixed-normed-localization-and-ambient-gluing.md).
Thus C↪D is homological, D=[k N;0 L], and its new source row
is the original projective (k,N). Write P_v=e_vH and P=P_w.
Set

    Uᵢ=coker(P₃ᵢ→P₂ᵢ),
    Vⱼ=coker(P₄ⱼ→P^{cⱼ}).                               (1.1)

Both maps are injective. For σᵢ this is path concatenation.
For τⱼ at least one component is a nonzero path from w to the
sink 4ⱼ, so the map from the one-dimensional projective P₄ⱼ
is injective.

The Uᵢ have k at 2ᵢ, the space Jᵢⱼ at each 4ⱼ, and zero
elsewhere; the direct arrow maps are the canonical inclusions.
The dimensions of Vⱼ are

    (Vⱼ)_w=k^{cⱼ},
    (Vⱼ)₂ᵢ=(Vⱼ)₃ᵢ=k^{cⱼ},
    dim (Vⱼ)₄ₗ=cⱼcₗ−δⱼₗ,
    (Vⱼ)_z=0.                                           (1.2)

The 2ᵢ→3ᵢ maps of Vⱼ are identities. All these modules depend
only on H, not on the multiplication in A.

Their Hom and Ext groups are

    Hom(Uᵢ,Uₕ)=δᵢₕk,       Hom(Vⱼ,Vₗ)=δⱼₗk,
    Hom(Uᵢ,Vⱼ)=Hom(Vⱼ,Uᵢ)=0,
    Ext¹(Vⱼ,Uᵢ)≅Jᵢⱼ,                                  (1.3)

and every other Ext¹ between these modules is zero. All higher Ext
groups vanish.

Here are the calculations. The resolution of Uᵢ gives, for every X,

    0→Hom(Uᵢ,X)→X₂ᵢ→X₃ᵢ→Ext¹(Uᵢ,X)→0.

For X=Uₕ the middle terms are δᵢₕk and zero, respectively.
For X=Vⱼ the middle map is an isomorphism. The resolution of Vⱼ
gives

    0→Hom(Vⱼ,X)→X_w^{cⱼ}→X₄ⱼ→Ext¹(Vⱼ,X)→0.

For X=Uᵢ this is zero mapping into Jᵢⱼ. For X=Vₗ the middle
map identifies with the full matrix space of dimension cⱼcₗ
mapping onto itself when j≠l, and onto its quotient by the
one-dimensional coevaluation line when j=l. It is surjective,
with the claimed kernel. These prove (1.3).

Old H-projectives remain C-projectives. The same resolutions compute
all the displayed groups in mod C for the modules supported on the old
vertices.

## 2. A hereditary bipartite kernel

Let R be the path algebra on vertices u₁,…,uₙ,v₁,…,vₙ with

    rᵢⱼ arrows vⱼ→uᵢ,     rᵢⱼ=dim Jᵢⱼ.               (2.1)

No two arrows are composable, so

    rad² R=0,    dim R=2n+Σᵢⱼrᵢⱼ=n+d.                  (2.2)

Its path basis is normed. The category

    F=Filt_H(U₁,…,Uₙ,V₁,…,Vₙ)                            (2.3)

is a wide hereditary category equivalent to mod R, with the indicated
simple objects.

One may construct the equivalence directly from (1.3). There are no
extensions within either layer, and only extensions of V-objects by
U-objects can be nonzero. Filtrations can therefore be reordered to
write every object as

    0→⊕ᵢ Uᵢ⊗Wᵢ → X → ⊕ⱼ Vⱼ⊗Zⱼ→0.

The extension is specified by maps Zⱼ→Wᵢ⊗Jᵢⱼ, precisely the
arrow maps for R after a temporary basis choice. The two layers are
Hom-orthogonal, so morphisms between such extensions are uniquely
the pairs of maps on Wᵢ and Zⱼ commuting with these arrow maps.
This identifies F, its kernels, cokernels and exact sequences with
mod R. Equivalently, this is the standard semibrick extension-category
construction in this two-layer situation.

The exact inclusion F→mod H induces a fully faithful bounded derived
functor: it preserves Hom and Ext¹ because F is full and extension
closed, and both categories are hereditary. The same statement holds
for the inclusion in mod C, since projective resolutions of old-corner
modules compute the same Ext groups. Its image is

    T_F=thick(U₁,…,Uₙ,V₁,…,Vₙ).                          (2.4)

The sequence consisting of all Vⱼ followed by all Uᵢ is exceptional:
each object has endomorphism ring k and no self-extensions, and no
Hom in any degree goes from a later object to an earlier one.
The associated finite thick subcategory is admissible in Dᵇ(mod C).
For completeness, a single exceptional object has right and left
projection functors given by RHom(E,-)⊗E and the corresponding
dual evaluation construction. All Hom complexes are bounded and
finite-dimensional here. Successively applying these projections
gives both adjoints for the thick subcategory of the sequence.
The same applies in Dᵇ(mod H).

For a bounded C-complex X, right orthogonality to all Uᵢ,Vⱼ
means that the complexes Hom_C(σᵢ,X) and Hom_C(τⱼ,X) are
quasi-isomorphisms. Since their terms are projective evaluations,
this is equivalent to every cohomology module of X satisfying the
locality conditions from the preceding note. The homological
restriction Dᵇ(mod D)→Dᵇ(mod C) identifies exactly these objects:
one inclusion follows from locality; for the other, lift the finite
Postnikov tower of X using full faithfulness on all Ext groups.

Thus

    T_F^⊥=image[Dᵇ(mod D)→Dᵇ(mod C)],
    ker(-⊗_C^L D)=T_F≅Dᵇ(mod R).                        (2.5)

The kernel equality follows from the admissible decomposition and
the adjunction between localization and restriction. The localization
kills every generator of T_F and is the identity on the local
component. These arguments also give the analogous statement for H→L.

All algebras here have finite global dimension, and all representing
modules are finite-dimensional. The projection functors therefore
preserve bounded finite-dimensional derived categories. We obtain a
bounded recollement with outer categories Dᵇ(mod R) and Dᵇ(mod D).
In particular the source problem has two fixed normed derived pieces.

## 3. The localization cokernel is an explicit injective cogenerator

Put

    X₀=D/C=(0,L/H),    Y=L/H.                             (3.1)

The equality holds as right C-modules: the source rows of C and D
agree. Since H→L is homological, Y⊗_H^L L=0. By (2.5),
Y belongs to F; the hereditary heart assertion follows as well from
the fully faithful exact embedding of mod R.

For Z∈F, orthogonality gives Hom_H(Z,L)=Ext¹_H(Z,L)=0.
Apply Hom_H(Z,-) to 0→H→L→Y→0. Since H is hereditary,

    Hom_H(Z,H)=0,
    Hom_H(Z,Y)≅Ext¹_H(Z,H),
    Ext¹_H(Z,Y)=0.                                      (3.2)

Thus Y is injective in F. If Hom_H(Z,Y)=0, (3.2) makes
RHom_H(Z,H)=0. The projective generator H generates its bounded
derived category, so this forces Z=0. Hence Y is an injective
cogenerator of F.

Its injective multiplicities follow from (1.1). Write I_{uᵢ},I_{vⱼ}
for the indecomposable injectives of F with socles Uᵢ,Vⱼ.
The number of paths ending at 2ᵢ is two, and at 3ᵢ is three.
There are 2cⱼ+3 paths ending at 4ⱼ and one ending at w.
Using Hom(Uᵢ,H)=Hom(Vⱼ,H)=0 and their projective resolutions gives

    dim Ext¹_H(Uᵢ,H)=3−2=1,
    dim Ext¹_H(Vⱼ,H)=(2cⱼ+3)−cⱼ=cⱼ+3.

Consequently

    Y≅⊕ᵢ I_{uᵢ} ⊕ ⊕ⱼ I_{vⱼ}^{cⱼ+3}.                  (3.3)

In particular E=End_H(Y)=End_C(X₀) is fixed by H. The endomorphism
algebra of the basic injective cogenerator of mod R is R itself.
Therefore E is a matrix expansion of R and has a normed basis. If
sⱼ=cⱼ+3, its dimension is

    dim E=n+Σⱼsⱼ²+Σᵢⱼrᵢⱼsⱼ.                           (3.4)

This identifies the concrete other algebra in the standard
localization-cokernel recollement, as well as its basic representative R.

## 4. The gluing can be expressed by an ordinary bimodule

The finite-dimensional C-module

    T=D⊕X₀                                                   (4.1)

is a classical tilting module of projective dimension at most one.

Indeed pd_C D≤1 was proved in Claim 112. The module X₀ is supported
on H and has projective dimension at most one there, so it has the
same bound over C. Homological restriction gives Ext¹_C(D,D)=0.
Orthogonality gives Hom_C(X₀,D)=Ext¹_C(X₀,D)=0.
Injectivity of Y in F gives Ext¹_C(X₀,X₀)=0.
Finally the sequence

    0→C→D→X₀→0                                           (4.2)

and Ext²_C(D,C)=0 give Ext¹_C(D,X₀)=0. The same sequence is
the required finite coresolution of the regular module by summands
of T. These are exactly the classical tilting conditions.

Its endomorphism algebra is the ordinary triangular algebra

    Γ(A)=End_C(T)=[ D(A)   0 ]
                   [  M    E ],                          (4.3)

where M=Hom_C(D,X₀). There is no omitted higher gluing operation
in this tilting endomorphism algebra. The usual tilting equivalence
gives Dᵇ(mod C)≅Dᵇ(mod Γ(A)).

There is a useful additional identification. The source projective
P₀=(k,N) has no maps to X₀, while the remaining summand of D_C
is (0,L). Hence

    M=Hom_H(L,Y).                                        (4.4)

As an E–D(A) bimodule, its right action factors through the quotient
D(A)→L. Its E–L bimodule structure is fixed, independent of A's
multiplication. This can also be read directly from precomposition:
the off-diagonal corner of D(A) maps the old summand into P₀,
and every map from P₀ to X₀ is zero.

After identifying D(A) with the fixed normed representative D₀,
the quotient map to L need not stay fixed. The normalization
automorphism of L changes how the fixed bimodule (4.4) is attached.
This retains the parameter; replacing Γ(A) by two abstract diagonal
algebras and the vector-space dimension of M would discard it.

For clarity, Γ(A) is not asserted to be normed, nor does its derived
equivalence with C(A) imply equal answers to the normed-basis problem.
The original module heart, or corresponding marked projective generator,
must be kept when using (4.3). Claim 76 already excludes a criterion of
the unmarked bounded derived category.

Applying Hom_C(-,X₀) to (4.2) gives the dimension identity

    dim M=dim E+dim X₀.                                  (4.5)

Here Ext¹_C(X₀,X₀)=0 supplies surjectivity. This is another numerical
invariant fixed across the family, without identifying the normalized
gluing action.

## 5. Consequence for the full-scope recognition problem

For every input A in the one-brick reduction, the derived localization
has two normed outer pieces determined only by the corner dimensions:

    kernel: Dᵇ(mod R),    R hereditary, dim R=d+n;
    target: Dᵇ(mod D₀),   D₀ as in Claim 112.

The actual cokernel endomorphism algebra E is normed too, and the
ordinary tilting gluing description (4.3) is available. All of this
holds over any field for split basic input algebras.

For the four-dimensional local normed/non-normed pair, R is the
three-arrow Kronecker algebra, of dimension five. The target has a
30-dimensional basic representative. The concrete numbers are

    dim H=18,    dim L=292,    dim Y=274,
    dim E=1+7²+3·7=71,
    dim M=71+274=345,
    dim Γ(A)=309+71+345=725.

Both 35-dimensional source algebras have the same two outer derived
categories. One has a normed basis and the other does not. These
numbers follow symbolically from the preceding formulas; no new
computer calculation is being asserted.

Thus neither the full localization target nor the full kernel category,
even together, gives the requested criterion. A full-scope positive
condition must address the gluing action and the original heart.
The present result makes those data concrete but does not recognize
their normed locus.

## 6. Classical mechanisms and source comparison

The localization setup and Tor assertions are the ones checked in the
preceding note. For the recollement from its cokernel, the precise
source is Frederik Marks and Jorge Vitória, *From ring epimorphisms
to universal localisations*, arXiv:1207.4669v1:

https://arxiv.org/abs/1207.4669v1 .

Local source:
references/items/arxiv/1207.4669v1/source/arxiv-source.tex.
Lines 435–449 treat the cokernel of an injective homological
localization of projective dimension at most one.
Lines 465–490 give the recollement with the endomorphism algebra of
the mapping cone when Hom(coker f,ker f)=0. Here ker f=0, so this
hypothesis holds. The paper uses left modules; taking opposite rings
gives the right-module convention here. The explicit calculation
(3.3) identifies its cokernel algebra in this particular family.

The source theorem concerns derived module categories without a
boundedness assertion at that point. Section 2 above separately
establishes the bounded finite-dimensional statement using the
exceptional generators and finite global dimensions. It is not
silently inferred from the unbounded statement alone.

The two-layer extension description is the standard semibrick
mechanism; §2 spells it out. The finite tilting conditions and ordinary
triangular endomorphism construction are classical. Section 4 verifies
all conditions here rather than claiming a new tilting theorem.
The new proof record is the explicit kernel, its injective
multiplicities, and their effect on this recognition program.
No exhaustive priority audit or novelty claim is made.

## Canonical implications

- Strengthen Claim 112 by the fixed hereditary kernel category and
  the explicit normed cokernel endomorphism algebra.
- Retain the ordinary triangular tilting model as a mechanism in the
  evidence; it does not supply a normedness-preserving reduction.
- Keep both the ambient gluing action and the original module heart
  in the remaining recognition task.
- Keep the full goal active and unresolved.
