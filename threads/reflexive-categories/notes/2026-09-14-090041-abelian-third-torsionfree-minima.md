# Abelian third-torsionfree categories and their minimum algebras

Date: 2026-09-14T09:00:41+09:00
Agent: /root
Status: proved/agent, with separately identified literature inputs

## Scope

Write T₃(B)=TF₃(B) for the ordinary third-torsionfree category:

T₃(B)={Y∈ref B : Ext¹_{Bᵒᵖ}(Y*,B)=0}.

All algebras and modules are finite-dimensional over a field k. Modules
are right modules unless indicated otherwise. Endomorphism rings multiply
by composition. D is k-duality; Y* is duality into the regular module.
Equivalence means k-linear additive equivalence, with no exact structure
specified. Abelian below means abelian as an abstract category; it does
not mean that its inclusion into the ambient module category is exact.

The current question asks whether T₃-equivalence classes have unique
minimum algebra representatives, beginning with classes of finite additive
type. This note answers the question for every class whose T₃ category is
abelian, including classes of infinite additive type. The nonabelian
minimum question remains open. The key calculation identifies a transported
T₃ category by morphisms in an additive quotient and Auslander–Reiten
translation. Its specialization connects the minimum problem to the
known smallest 1-precluster tilting category.

## Categorical kernels force the whole reflexive category

**Lemma 1.** Suppose proj B⊆E⊆ref B are full additive subcategories and
E has kernels. Then E=ref B.

If u:K→U is a categorical kernel of f:U→V in E, applying Hom_B(B,−)
shows that u is the ordinary module kernel: B∈E and this Hom functor is
the underlying-module functor. Every reflexive module Y is such a kernel
between projectives. Indeed, dualize a finite projective presentation
Q₁→Q₀→Y*→0 to obtain

0→Y≅Y**→Q₀*→Q₁*.

The categorical kernel in E therefore realizes Y. This proves the lemma.
In particular, if T₃(B) is abelian, then T₃(B)=ref B.

Hanihara's theorem says that ref B is abelian exactly when domdim B≥2.
His interpretation of Morita–Tachikawa then gives

B≃Morita End_R(M),    Hom_R(M,−):mod R ≃ ref End_R(M),       (1)

where M is a generator-cogenerator over a finite-dimensional R. Thus (1)
describes every representative of any abelian T₃-equivalence class.
If the category is specified as mod R, the base algebra recovered from
Morita–Tachikawa is Morita equivalent to this R, so M can be transported
to mod R. There is no representation-finiteness assumption here.

## An Auslander–Reiten quotient formula

Let M be a generator-cogenerator in mod R, put Γ=End_R(M), and write
F=Hom_R(M,−). Let τ be the usual Auslander–Reiten translation, with
τP=0 for projectives. Write [M](X,Y) for the subspace of Hom_R(X,Y)
consisting of maps factoring through an object of add M.

**Theorem 2.** For every X∈mod R there is an isomorphism of k-vector
spaces

D Ext¹_{Γᵒᵖ}(Hom_R(X,M),Γ)
  ≅ Hom_R(X,τM)/[M](X,τM).                                (2)

Consequently the inverse image under F of T₃(Γ) is

C_M={X∈mod R : (mod R/[add M])(X,τM)=0}.                  (3)

In particular,

T₃(Γ)=ref Γ  ⇔  τM∈add M.                               (4)

**Proof.** Full faithfulness of F identifies

(FX)*_Γ=Hom_Γ(FX,FM)≅Hom_R(X,M).

Set H=Hom_{Rᵒᵖ}(DM,−). We may replace R by a basic Morita equivalent
algebra; all terms in (2) are preserved. Since M is a cogenerator,
DM contains the left regular R-module as a summand. Thus H is fully
faithful and right adjoint to exact restriction to that corner. Moreover

H(DX)≅Hom_R(X,M),    H(DM)≅Γ

as left Γ-modules. The extension argument in the
[extension-detection note](2026-09-13-190728-torsionfree-equivalences-and-extension-detection.md#unrestricted-transport-at-degree-three)
only needs this generator and exact corner adjunction: extensions between
H(DX) and H(DM) correspond to extensions of DX by DM which remain exact
under H. Dualizing over k therefore identifies

Ext¹_{Γᵒᵖ}(Hom_R(X,M),Γ)≅ker δ_X,                        (5)

where

δ_X:Ext¹_R(M,X)→Hom_k(Hom_R(X,M),Ext¹_R(M,M)),
δ_X(ξ)(f)=f_*ξ.

For completeness, extension transport is onto as well as injective.
Apply the exact corner functor K to an extension between two H-images.
The adjunction unit maps this extension to its HK-image, with isomorphisms
at both ends. Left exactness of H and the original surjection onto H(DX)
force the latter row to be short exact; the middle unit is then an
isomorphism. The converse applies H to an H-exact extension.

Auslander–Reiten duality gives

D Ext¹_R(M,X)≅overline Hom_R(X,τM),

where the bar means quotient by maps factoring through injective
R-modules. Under this duality, the image of Dδ_X consists exactly of
compositions X→M→τM, modulo maps factoring through injectives. Indeed,
the dual of the target of δ_X is

Hom_R(X,M)⊗_k D Ext¹_R(M,M),

and naturality of the Auslander–Reiten pairing sends f⊗g to g∘f.
Finite sums of these compositions are the maps factoring through add M.
Every injective lies in add M, so the cokernel of Dδ_X is precisely the
right side of (2). Dualizing (5) proves (2). Reflexivity of FX and the
definition of T₃ give (3).

If τM∈add M, the quotient in (2) vanishes for every X. Conversely, if
it vanishes for every X, take X=τM. Its identity factors through add M,
so τM is a summand of an object in add M. This proves (4). ∎

This proof uses the injectively stable form of Auslander–Reiten duality;
replacing injectives by projectives in the barred Hom would be incorrect.
The vanishing test (3) is valid even when C_M is not abelian.

## All representatives and the canonical minimum in the abelian case

Define the additive subcategory

C₀(R)=add({R}∪{τʲ(DR):j≥0}),                             (6)

where DR denotes the right injective cogenerator D(_R R). Thus C₀(R)
is obtained by starting with all projectives and injectives and repeatedly
adjoining their τ-translates.

**Theorem 3.** For a finite-dimensional R:

1. There is a finite-dimensional B with T₃(B)≃mod R if and only if
   C₀(R) has finitely many indecomposable isomorphism classes.
2. All such B are, up to Morita equivalence, the algebras End_R(M),
   where M is a finite generator-cogenerator satisfying τM∈add M.
3. If these conditions hold and M₀ is a basic additive generator of
   C₀(R), then B_min=End_R(M₀) is the unique basic minimum algebra in
   this entire T₃-equivalence class. It is isomorphic to a corner of
   every basic representative, and is the unique basic representative
   with the least number of simple modules.

**Proof.** If T₃(B)≃mod R, Lemma 1 gives T₃(B)=ref B, and (1) realizes
B as an endomorphism algebra of a generator-cogenerator over R, up to
Morita equivalence. Theorem 2 forces τM∈add M. Such an M contains all
objects of (6), proving necessity in part 1 and the forward direction of
part 2.

Conversely, a finite M satisfying the conditions in part 2 gives
T₃(End_R M)=ref End_R M≃mod R by (1) and (4). If C₀(R) is finite,
its basic generator M₀ is such an M. This proves parts 1 and 2.

Every such add M contains C₀(R). After taking M basic, M₀ is a summand
of M. Projection onto M₀ therefore gives a corner isomorphic to B_min.
The number of simples of End_R(M) is the number of indecomposable
summands of basic M. Equality with the minimum forces add M=C₀(R),
and hence isomorphism of the basic endomorphism algebras. This proves
part 3. All constructions are preserved by equivalences of module
categories, which preserve projectives, injectives and almost split
sequences. Thus the minimum is intrinsic to the unpointed category. ∎

The theorem applies to every abelian algebra-realizable T₃ category:
Lemma 1 and Morita–Tachikawa show that such a category is necessarily
mod R for some finite-dimensional R. It is not restricted to abelian
categories equipped in advance with a chosen projective generator.

For representation-finite R, (6) is automatically finite. For
self-injective R it is already add R, even if R is representation-infinite.
For a representation-finite hereditary R it is all of mod R, so the
minimum is its classical Auslander algebra.

## Relation to known precluster tilting and homological bounds

For finite M containing all projectives and injectives, the condition
τM∈add M automatically implies τ⁻M∈add M. Indeed, τ gives a bijection
from all indecomposable nonprojectives to all indecomposable noninjectives.
The finite sets of nonprojective and noninjective summands of basic M
have the same size, since the algebra has equally many indecomposable
projectives and injectives, all present in M. The restricted injection
given by τ is therefore onto.

Thus the M in Theorem 3 are exactly the finite 1-precluster tilting
modules of Iyama–Solberg. The Ext-orthogonality part of their definition
is empty when n=1, and add M is functorially finite. Their source also
identifies the smallest such subcategory: an algebra admits one exactly
when it is τ-selfinjective, in which case

P₁=add{τ⁻ʲR:j≥0}=add{τʲ(DR):j≥0}=I₁.

This is C₀(R). Consequently the τ-closure minimum itself is known in
precluster tilting language. Theorem 2 and Lemma 1 explain why it is
also the global minimum for the unpointed additive T₃-equivalence class.
No novelty claim about the precluster tilting minimum is made here.

Their correspondence, at n=1, also gives the homological reformulation

T₃(B) is abelian
  ⇔ domdim B≥2 and id_B B≤2 and id_{Bᵒᵖ}B≤2.              (7)

For the forward implication, use Lemma 1, (1), (4), and the preceding
finite τ-stability argument, then apply their endomorphism-algebra
correspondence. For the reverse implication, their converse produces
a finite 1-precluster tilting module M; (1) and (4) apply. Their
terminology is “1-minimal Auslander–Gorenstein”; the word “minimal”
there names homological bounds, rather than our ordering of representatives.

For comparison, the previously proved reflexive minimum for the same
abelian category mod R is the basic algebra of End_R(R⊕DR). At degree
three one must additionally close these objects under τ. This explains
why the degree-three minimum need not equal the reflexive minimum.

## Partial intersection argument beyond the abelian case

Here is the direction established for a general ambient reflexive class.
Let M,N be basic reflexive generators over A, and let K be their common
indecomposable summands; in particular A∈add K. Let C_M⊆ref A and
C_N⊆ref A be the inverse images of the corresponding T₃ categories
under their reflexive enlargement equivalences. If C_M=C_N=E, then

E⊆C_K.                                                     (8)

To prove (8), fix X∈E and an indecomposable summand k of K. Suppose
0≠ξ∈Ext¹_{Aᵒᵖ}(X*,k*) is killed by pullback along every K*→X*.
Membership X∈C_M and the extension-detection criterion supply an
indecomposable m∈add M and m*→X* with nonzero pullback of ξ. Necessarily
m∉add K. Since m∈C_M=E=C_N, the same criterion supplies n∈add N
and n*→m* preserving nonzero pullback. Again n∉add K, since a composite
from K* to X* kills ξ. Continue alternating M and N.

All maps between these successive indecomposables are radical maps in
add(M*⊕N*): the exclusive summand sets have no isomorphism classes in
common, because duality is an equivalence on reflexives. The radical of
the finite-dimensional endomorphism algebra of M*⊕N* is nilpotent.
Sufficiently long composites vanish, contradicting the persistently
nonzero pullbacks. Thus no ξ exists; summing over k proves the detection
criterion for K, and hence (8).

The opposite inclusion is unresolved. The common summands might admit
new T₃ objects outside E. Thus (8) does not prove intersection closure,
and neither uniqueness of a minimum nor a counterexample has been
established here for general nonabelian T₃ categories.

## Checked literature

- Norihiro Hanihara, *Reflexive modules and Auslander-type conditions*,
  arXiv:2412.19625v1. Local source
  `references/items/arxiv/2412.19625v1/source/reflexive.tex`, lines
  633–635 (abelianness theorem), 702–712 (Morita–Tachikawa), and
  714–728 (the natural Hom equivalence used in (1)).
- Haruhisa Enomoto, *Classifications of exact structures and
  Cohen–Macaulay-finite algebras*, arXiv:1705.02163v4. Local source
  `references/items/arxiv/1705.02163v4/source/arxiv-source.tex`, lines
  1637–1662 (Auslander–Reiten duality and the pushout pairing). Applying
  this to the usual exact structure on mod R gives the duality in (2).
- Osamu Iyama and Øyvind Solberg, *Auslander-Gorenstein algebras and
  precluster tilting*, arXiv:1608.04179v2, Adv. Math. 326 (2018),
  200–240. Local source
  `references/items/arxiv/1608.04179v2/source/arxiv-source.tex`, lines
  914–949 (definition, τ-selfinjectivity, and least P₁=I₁),
  1370–1393 (homological bounds and opposite symmetry),
  1434–1448 and 1482–1534 (the two constructions), and 1538–1547
  (the correspondence). These match the n=1 specialization in (7).

## Canonical implications

The additive quotient formula is an unconditional transport test for
generator-cogenerator endomorphism algebras. Every abelian T₃-equivalence
class with an algebra representative has a unique minimum, constructed
by finite τ-closure of its intrinsic projectives and injectives.
For mod R the precise realization condition is τ-selfinjectivity.
The general nonabelian minimum problem remains open; (8) isolates the
missing direction of the intersection route. No computational assertion
is needed for these results.
