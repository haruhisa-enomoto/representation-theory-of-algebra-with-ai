# An indecomposable quotient with no minimal extension by the translate

Date: 2026-09-12T10:40:36+09:00
Agent: /root

Status: proved/agent. Supplementary QPA checks cover Q and F₂.

The minimal-extension question in Auslander–Reiten, *Representation
theory of Artin algebras IV. Invariants given by almost split sequences*,
has a negative answer. The counterexample is the path algebra of an
oriented Dynkin D₄ quiver over any field. All original hypotheses are
retained.

## Original question and source

Let Λ be an Artin algebra, let C be an indecomposable nonprojective
finite left Λ-module, and let V be an indecomposable proper quotient
of C. Must Ext¹_Λ(V,τC), where τ=DTr, contain a minimal element?
Here a minimal element is a nonzero extension class whose pullback
to every proper submodule of V is zero. Equivalently, it is a
nonsplit sequence 0→τC→E→V→0 that splits over every proper submodule
of V.

The source is Maurice Auslander and Idun Reiten, *Communications in
Algebra* 5(5) (1977), 443–518,
[DOI 10.1080/00927877708822180](https://doi.org/10.1080/00927877708822180).
The question is the last paragraph of §1, printed p. 452; the definition
and Proposition 1.2 are earlier in §1. The retyped copy has the definition
on PDF p. 3 and the question on PDF p. 5. Both retyped pages and the
original scan's PDF p. 10, printed p. 452, were visually checked using
the repository rendering tool.

Local source and reusable derivatives:

- `references/items/papers/benson-auslander-reiten-representation-theory-of-artin-algebras-iv-retyped/original/representation-theory-of-Artin-algebras-IV-retyped.pdf`;
- `references/derived/text/benson-auslander-reiten-representation-theory-of-artin-algebras-iv-retyped.txt`, lines 100–118 and 269–273;
- `references/derived/pages/representation-theory-of-Artin-algebras-IV-retyped_p3.png` and `_p5.png`;
- `references/derived/pages/representation-theory-of-Artin-algebras-IV_p10.png`.

This question was already retained under AUS-F042 in the reading audit's
source leads. It is now normalized as AUS-071. It is an explicit question
of the authors, not an additional hypothesis attached to another entry.
The preceding general request to characterize all pairs admitting minimal
extensions is broader; the result below answers the particular yes-or-no
question, not that entire classification request.

## The modules and the translate

Fix any field k. Take Λ=kQ with no relations and with arrows

    a: 1→3,    b: 2→3,    c: 3→4.

We use left modules and composition-order path products: ca is the
path 1→3→4. A module is therefore represented by vector spaces and maps
in the displayed arrow directions. There are four stationary paths,
three arrows and two paths of length two, so dim_k Λ=9. Put P_i=Λe_i
and I_i=D(e_iΛ).

Define C by the dimension vector (1,1,2,1). At vertex 3 choose a basis
e,f. Its arrow maps are

    a(1)=e,    b(1)=f,    c(e)=c(f)=1.

An endomorphism of C has scalar components at vertices 1, 2 and 4.
Commutativity with a and b makes its component at 3 diagonal;
commutativity with c makes both diagonal entries equal to the scalar
at 4. Thus End_Λ(C)=k and C is indecomposable.

There is a minimal projective presentation

    0 → P₄ → P₁⊕P₂ → C → 0.

The epimorphism is the identity at vertices 1 and 2, identifies the
two standard vectors at vertex 3 with e,f, and is (x,y)↦x+y at
vertex 4. Its kernel is P₄, embedded at vertex 4 by t↦(t,−t).
The epimorphism induces an isomorphism on tops, so it is a projective
cover. Its nonzero kernel also proves that C is nonprojective.

Applying Hom_Λ(−,Λ) to this presentation and then D identifies τC
with the kernel of

    I₄ → I₁⊕I₂.

Here I₄ has dimension vector (1,1,1,1), all arrow maps are identities,
and I₁=S₁, I₂=S₂. The displayed map is nonzero at both vertices 1
and 2, with the signs inherited from (1,−1). Its kernel has dimension
vector (0,0,1,1) and identity arrow c. Hence

    τC ≅ P₃.

This computation also works in characteristic two: both components
remain nonzero.

Define V by dimension vector (1,1,1,0), with a=b=1 and c=0.
Its endomorphisms are scalars, so V is indecomposable. The maps

    q₁=q₂=1,    q₃(e)=q₃(f)=1,    q₄=0

give an epimorphism q:C→V. It is proper since dim_k C=5 and dim_k V=3.
More explicitly, ker q≅S₃⊕S₄: its vector at vertex 3 is e−f, which
c kills. This kernel is different from τC≅P₃.

## Two proper submodules detect every extension

Inside V take U₁ with dimension vector (1,0,1,0) and U₂ with dimension
vector (0,1,1,0), using the inherited identity arrow maps. They are
proper submodules, their sum is V, and their intersection is S₃.
Consequently there is an exact sequence

    0 → S₃ → U₁⊕U₂ → V → 0,

where the final map is the sum of the two inclusions.

Since the arrow c of P₃ is an isomorphism, commutativity with c forces
every map S₃→P₃ to vanish. Applying Hom_Λ(−,P₃) to the last exact
sequence therefore gives an injection

    Ext¹_Λ(V,P₃) → Ext¹_Λ(U₁,P₃) ⊕ Ext¹_Λ(U₂,P₃).

Its components are precisely restriction to U₁ and U₂. If an extension
of V by τC=P₃ splits on every proper submodule, both components vanish;
injectivity then forces the extension itself to split. There is no
minimal element, proving the negative answer.

The extension space is not zero. A projective cover P₁⊕P₂→V has
kernel P₃⊕P₄. Since Hom(P₁,P₃)=Hom(P₂,P₃)=0 and both
Hom(P₃,P₃) and Hom(P₄,P₃) have dimension one,

    dim_k Ext¹(V,P₃)=2.

Likewise, 0→P₄→P_i→U_i→0 gives dim_k Ext¹(U_i,P₃)=1 for i=1,2.
The restriction injection is thus an isomorphism between two-dimensional
spaces. No exhaustion of all submodules or all extension classes is
needed. More generally, the same argument applies whenever V=U₁+U₂
and Hom(U₁∩U₂,T)=0 for the coefficient module T.

## Verification and literature boundary

The [verification program](../../../experiments/auslander-questions/verify_minimal_extension_counterexample.py)
constructs the algebra, modules and maps through QPA's Python binding.
Over Q and F₂ it checks indecomposability by one-dimensional endomorphism
rings, nonprojectivity, the minimal projective presentation, τC≅P₃,
the proper quotient, the two proper inclusions, their sum presentation,
its kernel, the decisive Hom vanishing and the three Ext dimensions.
The [computation record](../../../results/auslander-questions/minimal-extension-counterexample.md)
gives commands, conventions and the certificate path. These finite
checks supplement the preceding proof over every field.

The initial title-based forward-citation query failed to identify the
article. A DOI-based query completed both enabled providers on September
12: Semantic Scholar returned 222 records and OpenAlex 216, yielding
238 deduplicated records. Their titles were screened. Targeted public
searches and the local minimal-element discussion in Auslander's
*Applications of morphisms determined by modules*, §4, Proposition 4.5
(retyped PDF p. 29), did not identify an exact prior settlement. That
proposition obtains minimal classes by restricting a given extension
to a suitable submodule; it does not prescribe every quotient of C.

The complete citation-provider output is preserved at
`data/auslander-questions/minimal-extension-counterexample-citations.json`.
Complete pagination is not exhaustive reading of all citing papers or
certification of publication priority. This proof was obtained directly
from the displayed modules; no owner check or novelty claim is recorded.

## Canonical implications

AUS-071 is refuted by an agent proof, already for a hereditary Dynkin
algebra over every field. The claim catalog records this as Claim 54.
This answers an additional original question retained in the Auslander
source pool and completes the renewed free-choice goal. It does not
recount AUS-041 or AUS-042, whose earlier completion correction remains
in force. AUS-036 and other unresolved original entries are unaffected.
