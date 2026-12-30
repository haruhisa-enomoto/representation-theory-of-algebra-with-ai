# Audit of the two-fold trivial-extension reduction

Date: 2026-09-12T22:52:59+09:00
Agent: /root
Evidence: first-principles proof audit and targeted literature check

## Verdict

The transport theorem passes this audit. Its proof establishes

```text
Tachikawa II(T_2(A)) implies ARC(A)
```

for every finite-dimensional algebra A over every field k. Combining this
with the checked classical implications gives

```text
TC2_all,k ⇔ ARC_all,k ⇔ GNC_all,k ⇔ AGC_all,k ⇔ NC_all,k.
```

Each node means validity for every finite-dimensional k-algebra in its
definition; TC2 ranges over self-injective algebras. These are universal
equivalences, not equivalences of conditions on one algebra. They do not
prove any of the conjectures.

No mathematical correction to claim 27 is required by this audit. The
result remains **proved/agent**, not owner-checked. This audit was conducted
by the current lead without subagents, by reconstructing the argument rather
than treating the previous audit endorsements as proof.

The additional implication TC2_all,k ⇒ ARC_all,k is not supplied by the
checked conventional implication diagrams. No matching antecedent was found
in the targeted search. **Novelty remains unresolved:** the search is not an
exhaustive reading of the older literature, and part of the citation-provider
coverage failed. If new, this is a substantial standalone short-paper result.
The outstanding publication question is attribution and priority, not a gap
identified in the proof below.

This report assumes familiarity with finite-dimensional algebras, tensor
products, projective resolutions, Ext, and injective modules. All modules
below are finite-dimensional left modules unless a side is displayed.

## 1. Exact theorem being audited

Let A be a nonzero finite-dimensional k-algebra and D=Hom_k(-,k). Give
W=DA its usual A–A-bimodule structure:

```text
(a φ b)(c)=φ(bca).
```

Define Λ on A⊕W⊕W⊕A by

```text
[a φ; ψ b] [a′ φ′; ψ′ b′]
  = [aa′, aφ′+φb′; ψa′+bψ′, bb′].
```

Both products between off-diagonal blocks are zero. This is the two-fold
trivial extension T_2(A), of dimension 4 dim_k A. Set e=diag(1,0),
f=diag(0,1), and F(X)=Λe⊗_A X, identifying eΛe with A.

The theorem asserts:

* Λ is Frobenius, hence self-injective on both sides.
* If Ext_A^i(X,A)=0 for every i>0, then for every finite Y and n≥0,
  Ext_Λ^n(FX,FY)≅Ext_A^n(X,Y), naturally.
* On all finite modules, F is fully faithful, preserves stable Hom, and
  preserves and reflects projectivity.

The full claim and original proof are in
[claim 27](../CLAIMS.md#27-self-injective-transport-and-universal-nakayama-equivalences)
and the [September 10 note](2026-09-10-163013-two-fold-trivial-extension-and-universal-nakayama-equivalences.md).

## 2. Algebra and self-injectivity

Associativity does not require a condition on A beyond associativity.
Indeed, Λ is the square-zero extension of A×A by the bimodule consisting
of the two off-diagonal copies of DA. The bimodule identities imply
associativity, and diag(1,1) is the identity.

Define the linear functional λ and the map σ by

```text
λ([a φ; ψ b])=φ(1)+ψ(1),
σ([a φ; ψ b])=[b ψ; φ a].
```

Direct multiplication gives

```text
λ(xy)=φ′(a)+φ(b′)+ψ(a′)+ψ′(b)=λ(yσ(x)).
```

The pairing is nondegenerate: varying φ′ detects a, varying b′ detects φ,
varying a′ detects ψ, and varying ψ′ detects b. Each test can be performed
with the other three blocks of y zero. Thus the map

```text
Λ → DΛ,   x ↦ (y ↦ λ(yx))
```

is an isomorphism of left Λ-modules. The left action on DΛ here is
(r·h)(y)=h(yr). The dual of the projective right regular module is injective,
so Λ is left self-injective; the right-module argument is identical.

The displayed σ is an algebra automorphism and σ²=1. It is a Nakayama
automorphism for the indicated convention. No division by 2, algebraic
closure, separability, or splitness enters the argument.

This also checks the identification with the standard construction:
Chan–Darpö–Iyama–Marczinzik define the r-fold trivial extension with exactly
these matrix blocks for r=2. Their source explicitly states its
self-injectivity. Source: arXiv:2012.11927v4, lines 438–466

**Scope warning.** Λ is generally not symmetric. For A=k it is the
radical-square-zero algebra of an oriented two-cycle: the top and socle of
each indecomposable projective have different simple labels. The theorem
therefore does not reduce ARC to Tachikawa II for symmetric algebras.
Order two of the Nakayama automorphism does not remove this distinction.

## 3. Why induction preserves the required resolution

As a right A-module, Λe=A⊕DA. If P_•→X is a projective A-resolution,
finite-dimensional tensor–Hom duality identifies complexes

```text
D(DA⊗_A P_•) ≅ Hom_A(P_•,DDA) ≅ Hom_A(P_•,A).
```

The module side is essential: the right A-action on DA dualizes to the
left regular A-action on DDA. Consequently

```text
D Tor_i^A(DA,X) ≅ Ext_A^i(X,A).
```

Under the hypothesis on X, all positive Tor groups vanish. Thus
Λe⊗_A P_• is exact in positive homological degrees and has zeroth homology
FX. Every term is Λ-projective, since P_i is a summand of a finite sum of
copies of A and Λe is Λ-projective. This is an ordinary projective
resolution of an ordinary finite module.

There is no passage from finite-degree vanishing to all-degree vanishing,
no interchange of infinite products, and no assumption of a bounded
resolution. Duality is exact and applied degreewise. In particular F is
not being asserted exact on all A-modules: its exactness on this resolution
is proved using the precise regular Ext hypothesis.

## 4. Ext, projectivity, and stable morphisms

The induction–restriction adjunction says

```text
Hom_Λ(Λe⊗_A P,Z) ≅ Hom_A(P,eZ).
```

Furthermore eFY≅Y canonically. Apply the adjunction to every term of the
resolution in section 3 with Z=FY. It identifies the cochain complexes,
including their differentials, and proves the claimed Ext isomorphisms.
There is no hypothesis on Y.

Taking degree-zero Hom directly in the adjunction, without a resolution,
shows F is fully faithful for every X and Y. The identification respects
composition and identities, hence preserves endomorphism rings and
indecomposability.

Projectivity reflection needs an argument; it cannot be inferred by simply
restricting an arbitrary Λ-projective. Choose an epimorphism A^m→X.
Right exactness of F gives (Λe)^m→FX. If FX is projective, this epimorphism
splits. Applying the exact functor e(-) gives a splitting of A^m→X.
Conversely, F sends projectives to projectives by its definition.

For stable Hom, any map factoring through a Λ-projective factors through a
finite sum of Λe and Λf. Under adjunction, the composites through Λe are
exactly maps X→A→Y. A map FX→Λf is determined by a map X→eΛf=DA,
whereas a map Λf→FY is determined by an element of fFY=DA⊗_A Y.
Their composite is zero because eΛf acts trivially on fFY: it is a product
of the two off-diagonal blocks. Since FX is generated by eFX, vanishing
there proves vanishing everywhere. Quotienting by projective-factor maps
therefore gives the stable Hom isomorphism for arbitrary X,Y.

The Yoneda-product assertion also passes. The class
{X : Ext_A^{>0}(X,A)=0} is extension-closed, and F is exact on its short
exact sequences by the same Tor calculation. It therefore transports
Yoneda extensions and their splicing. For Gorenstein-projective inputs
it is an exact functor of Frobenius categories preserving projectives,
so the stated stable triangulated functor follows as well. These extra
properties are not needed for the conjecture implication.

## 5. Audit of the conjecture consequences

Write ARC(A) for the assertion that Ext_A^{>0}(X,X⊕A)=0 forces X
projective. Write TC2(B), for self-injective B, for the assertion that
Ext_B^{>0}(N,N)=0 forces N projective.

An ARC test module X satisfies the hypothesis of section 3. Section 4
makes FX self-orthogonal over the self-injective algebra T_2(A).
TC2(T_2(A)) makes FX projective, and projectivity reflection makes X
projective. This proves TC2_all,k ⇒ ARC_all,k. The reverse follows by
applying ARC to a self-injective algebra: regular positive Ext vanishes
for every source module.

For the other nodes, GNC says every indecomposable injective occurs in
the minimal injective resolution of the regular module. AGC says that
the Auslander condition pd I^i≤i on that resolution forces finite
self-injective dimensions on both sides. NC says that if every I^i is
projective, the algebra is self-injective.

| Implication | Evidence and audit finding |
|---|---|
| ARC_all,k ⇔ GNC_all,k | Classical Auslander–Reiten equivalence. Christensen–Holm explicitly record the same-fixed-field universal scope, and the distinction from a fixed-algebra equivalence. |
| GNC(A) ⇒ AGC(A) | Under the Auslander condition, occurrence of the finitely many indecomposable injectives gives a finite maximum of their projective dimensions. Duality gives finite opposite self-injective dimension; the classical symmetry theorem under the Auslander condition supplies the other side. Tang–Huang give this argument explicitly. |
| AGC(A) ⇒ NC(A) | An all-projective injective resolution satisfies the Auslander condition, hence has finite length by AGC. Its last projective term splits off; working backwards forces the initial embedding of A into I^0 to split. Thus A is injective. |
| NC_all,k ⇒ TC2_all,k | Classical Müller–Tachikawa reduction using End_B(B⊕N) for self-injective B and self-orthogonal N. The endomorphism algebra stays finite-dimensional over k. |
| TC2_all,k ⇒ ARC_all,k | The construction independently verified in sections 2–4. This is the additional arrow supplied by the project proof. |

The first and fourth entries use classical theorems with exact source
matches; this audit does not reprove the entire Morita–Tachikawa
correspondence or the Auslander–Reiten equivalence. Their application and
field scopes have been checked. Together the five arrows form a cycle.

Tachikawa I follows too. If Ext_A^{>0}(DA,A)=0, the injective module DA
has Ext_A^{>0}(DA,DA)=0 automatically. ARC(A) makes DA projective. Since
DA contains every indecomposable injective and there are as many injective
as projective isomorphism classes, all projectives are then injective.
Thus A is self-injective.

The chain has no circular proof dependency: the new transport uses only
ordinary algebra, duality, and adjunction; none of the conjectures is used
to establish the transport. TC2 is invoked only after the module is built.
Neither Gorenstein symmetry nor finitistic dimension is inserted as an
unproved premise. SNC, GSC, FDC, and the symmetric-only version of TC2 are
not added to the equivalence.

## 6. Literature attribution and novelty limits

The load-bearing source passages checked in their existing versioned TeX
are:

| Source | Locator and what it establishes |
|---|---|
| Christensen–Holm, *Algebras that satisfy Auslander's condition on vanishing of cohomology*, arXiv:0801.0401v2 | `source/ac.tex`, lines 1580–1624: universal GNC/ARC equivalence over the same field. Lines 1660–1710: NC equivalent to the conjunction TC1 and TC2, diagram A.3, and the explicit fixed-algebra warning. |
| Tang–Huang, *Higher differential objects in additive categories*, arXiv:1912.10409v1 | `source/arxiv-source.tex`, lines 963–987: definitions of GNC, AGC and NC, and the argument GNC⇒AGC. Unrelated FDC arrows in the same diagram are not used. |
| Chan–Darpö–Iyama–Marczinzik, *Periodic trivial extension algebras and fractionally Calabi–Yau algebras*, arXiv:2012.11927v4 | `source/arxiv-source.tex`, lines 438–466: the standard algebra T_r(A), its matrix form, self-injectivity and cyclic Nakayama automorphism. |
| Chen–Xi, arXiv:2208.14712v2, published as *Homological theory of self-orthogonal modules*, Trans. AMS 378 (2025), 7287–7335 | `source/arxiv-source.tex`, lines 160–185: TC1/TC2 definitions, their conjunction equivalent to NC, and the endomorphism-algebra formulation of TC2. |
| Chen–Xi, *Virtually Gorenstein algebras of infinite dominant dimension*, arXiv:2509.04990v1 | `source/VGADM-arxiv.tex`, lines 162–187: the generator-cogenerator formulation, Müller’s dominant-dimension criterion, and the conventional conjunction TC1 and TC2. The published 2026 DOI is 10.1016/j.jpaa.2026.108224. |

These paths are relative to `references/items/arxiv/<versioned-id>/`.
Public records: [Christensen–Holm](https://arxiv.org/abs/0801.0401v2),
[Tang–Huang](https://arxiv.org/abs/1912.10409v1),
[Chan–Darpö–Iyama–Marczinzik](https://arxiv.org/abs/2012.11927v4),
[Chen–Xi on orthogonal modules](https://arxiv.org/abs/2208.14712v2), and
[Chen–Xi on infinite dominant dimension](https://arxiv.org/abs/2509.04990v1).

Local catalog lookup preceded discovery. Targeted public searches used
Tachikawa and Auslander–Reiten together with “two-fold trivial”, “twofold”,
“repetitive”, “induction”, “Tor”, and “corner”. Some apparent matches concern
the different Auslander–Reiten conjecture about simple-module counts under
stable equivalence. Those do not establish the self-extension assertion.
Existing Hoshino and Yamagata derivatives were inspected for historical
leads; their extracted formulas were not used as proof evidence.

Three forward-citation queries were run with the repository helper:

```text
uv run python tools/reference_citations.py arxiv:2208.14712v2
uv run python tools/reference_citations.py doi:10.1090/tran/9426
uv run python tools/reference_citations.py doi:10.1090/S0002-9939-1975-0389977-6
```

The arXiv-title query returned zero Semantic Scholar citations and an
OpenAlex title-resolution error. The published DOI repaired that lookup:
both providers completed, with one combined citing work, the Chen–Xi
infinite-dominant-dimension paper above. Its local v1 introduction was
checked; the publisher page was inaccessible, so no complete comparison
with the published 2026 text is claimed.

For the original 1975 Auslander–Reiten paper, Semantic Scholar returned
HTTP 429. OpenAlex reported 168 citations and retrieved 167; the helper
returned 163 records after deduplication. Those records were discovery
leads, not 163 papers read and cleared. In particular, older work on tilting
and self-injective algebras still deserves targeted examination before a
claim of priority. No Google Scholar forward-citation audit was completed.

The checked sources support the conventional implication chain, and none
of their checked passages states the additional TC2⇒ARC arrow. This is
positive evidence for further novelty investigation, not a certification
that the result is absent from the literature.

## 7. Publication assessment and remaining work

If the reduction is new, a short standalone paper is warranted: it identifies
the universal strengths of several longstanding conjectures and gives an
explicit finite-dimensional transport theorem. The argument’s brevity does
not diminish those consequences.

A paper should credit T_2(A) as a standard construction and separate the
new transport implication from the classical arrows. Its main statement
should quantify over all finite-dimensional algebras over a fixed field.
It should not advertise a proof of the conjectures themselves or a reduction
to symmetric algebras.

No missing mathematical lemma was found. The remaining work before treating
this as a new publication result is a more focused priority check in the
older trivial-extension and tilting literature and an owner or external
expert check of the short proof. These are recommendations, not additional
mathematical hypotheses. No manuscript was drafted and no external message
was sent as part of this audit. No computation or `data/` output was produced.
