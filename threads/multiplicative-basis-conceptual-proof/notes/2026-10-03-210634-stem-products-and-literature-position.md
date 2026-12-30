# Stem products and the literature position of the deformation proof

Date: 2026-10-03T21:06:34+09:00
Agent: Codex (GPT-6)
Status: source-checked attribution follow-up; the graded Hochschild comparison below is a proved/agent deduction from a classical spectral sequence. Priority of the specialized integral proof remains unresolved.

## Principal conclusions

The conceptual multiplicative-basis manuscript reconstructs several classical objects and results. Its span product is exactly the classical stem product. BGRS already recover this product intrinsically from the ray category, construct associative mixtures of ray and stem multiplication, classify the resulting characteristic-two forms, and interpolate between a standard form and a chosen mixture by an algebraic family. These are direct predecessors, beyond the historical connection to Kupisch identified in the [first citation audit](2026-10-03-204840-conceptual-paper-citation-and-credit-audit.md).

The defensible description of the manuscript is a deformation-theoretic proof of classical multiplicative-basis and standard-form results, with a particular integral method for reaching the classical forms. The specialized partial derivation lift, comparison modulo four, and proof that residual Hochschild classes have representatives on zero products are the most substantial candidates for a distinct contribution. Their priority is not established by this audit. The existing associative products and characteristic-two exceptional algebras should receive direct attribution.

Further necessary comparisons are the Cartan–Eilenberg/Buchweitz–Liu Hochschild comparison, Bautista–Salmerón's module-theoretic comparison with the standard form, Bongartz's shorter treatment of mild contours, and the deformed-preprojective literature. The latter contains corrected hypotheses, so its results require particular care when compared with arbitrary positive mesh perturbations.

The discussion presupposes familiarity with finite-dimensional algebras, almost split sequences, and Hochschild cohomology. Unless explicitly broadened, k is algebraically closed and the algebra is basic and representation-finite. Products of paths below are read from left to right, as in the manuscript. A ray is an orbit under the units of the two endpoint endomorphism rings. For a ray r, write U_r for its generated endpoint subbimodule. The ray product can be zero even when U_r U_s is nonzero.

This note compares the same 79-page manuscript and TeX snapshot identified in the first audit. It sharpens that audit's C3/C8/C9 relationships; the earlier note remains a record of the initial inspection. No manuscript theorem is changed here.

## 1. The span product is the stem product, including its intrinsic formula

For composable rays r:x→y and s:y→z, the manuscript defines r*s to be the ray generating U_r U_s, or zero if that product is zero. This is precisely multiplication in the stem category. The correspondence sends a ray to its generated subbimodule; it changes multiplication, not the underlying indexing of morphisms.

BGRS §9.1, printed p.268, treats any uniserial base category Σ. It defines the stem product by taking the infimum of the products λρμ over middle endomorphisms ρ, in the ordering from §1.7(e). Associativity follows from multiplication of generated subobjects. It also records the identities

```text
(Σˢ)ˢ = Σˢ = (Σʳ)ˢ,       (Σˢ)ʳ = Σʳ,
```

where superscripts s and r denote stem and ray category. In particular, taking rays loses no information needed to recover the stem category.

In the manuscript's local monogenic notation, every nonzero middle endomorphism is a power of the local radical ray q_y. The infimum selects the ray generating the largest surviving endpoint subbimodule. Thus the same construction reads

```text
r*s = r q_y^n s,  for the least n ≥ 0 with r q_y^n s ≠ 0,
```

and is zero if no such n exists. This is the formula of `prop:intrinsic-span-product`. It is an explicit coordinate form of BGRS's construction, including its intrinsic determination and associativity. The scope of BGRS §9.1 is broader than the manuscript's representation-finite setting.

**Attribution consequence.** Introduce the terminology as “the stem product, which we describe through the spans of rays,” and cite BGRS §9.1 at both the definition and the intrinsic-product proposition. A direct proof remains useful. It should be presented as a proof of this known construction.

Kupisch's *Symmetrische Algebren mit endlich vielen unzerlegbaren Darstellungen. I* (1965), DOI [10.1515/crll.1965.219.1](https://doi.org/10.1515/crll.1965.219.1), is credited by BGRS there. The original was not accessible in this inspection; its exact theorem scope is therefore not certified here. This limitation does not affect the direct BGRS match. Bongartz's 2023 account, §§8.1–8.2, independently explains the subbimodule construction and explicitly states that stem and ray categories determine each other.

A separate statement must remain separate: `cor:active-zero-pairs` says that when rs=0 but r*s≠0, the inputs are whole, only one radical insertion is needed, and the output lies in the endpoint socle. Those finite-type restrictions are additional to the general intrinsic formula. This inspection does not identify the manuscript's exact whole-Hom formulation with a particular classical lemma. BGRS §§2.4–2.5 supply closely related singular-path structure and endpoint-annihilation results, which should be cited without pretending that the dictionary for arbitrary composite rays has already been proved.

## 2. Binary mixtures and a deformation family already occur in BGRS

A penny-farthing is a contour consisting of a directed cycle and a square of a loop at its base. In BGRS §9.2, a Riedtmann contour is a penny-farthing for which a specified composition with that loop inserted remains nonzero. For a subset N of these contours, BGRS define P_N by using stem multiplication on triples belonging to a selected contour and ray multiplication elsewhere.

Their conclusions give the following precise comparisons.

| Classical source | Established result | Manuscript relationship |
|---|---|---|
| BGRS §9.2, p.269 | P_N is associative and has ray category P | Direct predecessor for binary mixtures and preservation of rays |
| §9.3, pp.269–270 | H²(P_N,Z)=0 for every abelian coefficient group Z, under the stated mildness and chain hypotheses | Scalar normalization of a seminormed basis; this H² is category/contour cohomology, not all Hochschild HH² |
| §9.5, p.270 | In characteristic two, the algebra is k(P_N), with N detected by its nonstandard contour supports | The exceptional multiplication tables and their exhaustiveness are classical |
| §9.6, pp.270–271 | Marked forms of a mild P with no infinite chain are classified by subsets N in characteristic two; away from two there is one marked form | The manuscript's final algebras do not constitute a new classification |
| §9.7, p.271 | There is an algebraic family A_t with A_0=kP, A_1=k(P_N), and every nonzero fibre isomorphic to A_1 | A ray-to-stem interpolation is already part of the classical proof |

Here a marked form includes an identification of its ray category with P. Forgetting that identification introduces the action of automorphisms of P; it is not correct to say that subsets classify unmarked algebras without this qualification. Bongartz's 2013 survey §3.7, Theorem 10, makes the automorphism-orbit statement explicit.

In §9.7, the exceptional products are multiplied by t: in BGRS notation, λ·_tμ=tλρμ for the designated pairs crossing a selected Riedtmann contour. Other products stay fixed. Their §9.2 associativity argument applies, and §9.3 removes the nonzero scalar by a change of basis. Thus “interpolate from a zero ray product to a nonzero stem product and obtain multiplicative bases at binary values” is a classical construction.

The manuscript gives a different organization. It takes all pairs Z={(r,s):rs=0, r*s≠0}, imposes the coefficient equalities occurring in the Hochschild cocycle equations, and assigns one variable T_E to each resulting equivalence class E. Its proof uses the vanishing of nested correction insertions and works integrally.

Two distinctions are essential:

- The manuscript's E index supported cocycles **before** passage to HH². Some are coboundaries; the manuscript's own nine-dimensional example gives a varying table with isomorphic fibres. E therefore cannot simply be called the set of independent nonstandard forms or residual mesh components.
- The classical classification of field-valued forms does not classify a deformation functor over nonreduced bases. It does not, by itself, prove the manuscript's tangent-space coverage, comparison modulo four, or compatibility with extra weights.

An exact identification between the nontrivial indicator directions and the classical contour parameters would be useful exposition, but it has not been established here. Until that dictionary is supplied, describe the current construction as an integral cocycle organization of ray/stem mixtures with classical predecessors, rather than asserting either complete identity of parameter spaces or novelty of the mixed products.

There is also a scope gain to preserve: BGRS state the construction and classification for mild categories with no infinite chain. Finite representation type is a sufficient special case. The manuscript's new proof should state its actual hypotheses, while acknowledging the broader classical theorem.

**Loop-free consequence.** A nonstandard form in this classification requires a Riedtmann contour, hence an ordinary quiver loop. Consequently, loop-free standardness in the manuscript's scope is already a consequence of BGRS. The separate supplement offers a route through support restrictions and derivation groups; it does not give a previously unknown standardness conclusion.

## 3. The Hochschild comparison has a classical formal explanation

Buchweitz–Liu, *Hochschild cohomology and representation-finite algebras* (2004), Proposition 3.9, pp.374–375, recalls two spectral sequences from Cartan–Eilenberg, *Homological Algebra*, p.346. They compare the Hochschild cohomology of two algebras through a bimodule. Their Theorem 3.10 applies them to pseudotilting modules. Buchweitz's *Morita contexts, idempotents, and Hochschild cohomology*, §4, independently constructs the natural Hochschild restriction to an idempotent corner.

The ungraded pseudotilting theorem must not be applied directly to the manuscript's generator: negative internal-degree self-extensions need not vanish. Its **graded spectral-sequence argument** does apply, as follows.

**Graded consequence (proved/agent).** Let A be a finite-dimensional graded k-algebra and M a finite-dimensional graded right A-module containing the regularly graded A as a graded direct summand. Put B=End_A(M), with homogeneous endomorphisms graded by the degree they raise. Suppose

```text
B_d = 0 for d<0,
Ext_A^q(M,M)_d = 0 for q>0 and d≥0.
```

Then the natural comparison gives

```text
HH^n(B)_d ≅ HH^n(A)_d   for every n≥0 and d≥0.
```

**Argument.** If e projects onto the A summand, then M≅Be as a graded left B-module. Thus M is left B-projective and the double-centralizer identification is End_B(M)≅Aᵒᵖ, with the handedness adjustment for right A-modules. The first Cartan–Eilenberg spectral sequence collapses to identify the common bimodule-Ext target with HH*(A). The second has terms

```text
E₂^(p,q) = HH^p(B, Ext_A^q(M,M)).
```

For q>0, the coefficient bimodule has only negative internal degrees. A degree-d Hochschild cochain on B with d≥0 has inputs of nonnegative total degree and hence would have to take values in a nonnegative degree. It is zero. In each such internal degree all positive-q rows vanish, leaving precisely the q=0 row HH^p(B,B). The first-quadrant spectral sequence therefore yields the asserted comparison. All constructions respect internal grading. This is the same comparison with the projective corner, expressed through the bimodule M.

For the manuscript, take A=A₀ and M the sum of its degree-normalized indecomposables. Equation `eq:normalized-hom-degrees` and `lem:positive-ext-vanishing` supply the two hypotheses. The cohomological comparison behind `prop:hochschild-mesh-restriction` is therefore a consequence of this classical framework. Identifying HH² of the mesh category with the cokernel of the mesh derivative still uses the presentation and flatness arguments.

This gives a useful generality correction: the formal comparison is not intrinsically confined to n=2 or strictly positive degrees. The proposition's mesh-derivative interpretation is degree-two information, but the comparison of Hochschild groups has the broader range above. This deduction does not assert an integral comparison over Z/4; the necessary base-ring hypotheses and resolutions must be checked separately.

**Attribution consequence.** Cite Cartan–Eilenberg through Buchweitz–Liu Proposition 3.9 and the corner-comparison literature. Retain the manuscript's explicit module-lifting proof for its finite deformation and weight compatibility, but do not present the underlying Hochschild comparison principle as new.

## 4. Module comparison, local contours, and preprojective deformations

### Standard forms and their modules

Bautista–Salmerón, *On non-standard algebras and their representations* (1991), Theorem 1.9 and Remark 1.10, give a bijection of module isomorphism classes with those of the standard form, preserving dimension and indecomposability and inducing an isomorphism of Auslander–Reiten translation quivers. Their theorem concerns bounded fitting categories, a class defined by explicit contour and presentation conditions. Remark 1.10 explains that mild categories with ray categories having no infinite chain satisfy those conditions.

Their proof compares module categories modulo ideals associated with simple modules, using Ext¹ functors. This is a relevant earlier module-theoretic approach. It is not the same assertion as unique compatible lifts over a specified filtered deformation ring, but it precludes presenting the comparison of indecomposable modules with the standard form as a new discovery. It also provides a broader related setting for the completeness corollary recommended in the [generality audit](2026-10-03-204840-conceptual-paper-statement-generality-audit.md).

### Modern treatment of the local contour geometry

Bongartz, *On mild contours in ray categories*, arXiv:1201.1434v2, proves that mild nondeep contours are dumb-bells, penny-farthings, or diamonds and gives disjointness results under small-subcategory hypotheses. The source's theorem statements use four points for structure, five for arrow-disjointness, and six for disjointness of supports, in the specific local tests defined there. These are not unqualified assertions that checking any four objects proves all of mildness.

The paper explicitly supplies a shorter proof of the diamond case without the earlier lists. A historical comparison should therefore include this modern proof. The current coefficient-retraction and crown exclusions may still differ, but “classical proofs require the full old case lists” would be too broad.

Bongartz's 2023 account §9.5 also gives the two-object exceptional family with relations βα=0, αβ=γ²+aγ³, γ⁴=0. Its standard and nonstandard characteristic-two members share the ray/stem data. This is an explicit classical relative of the manuscript's nondeep return model, not a newly discovered exceptional algebra.

### Deformed preprojective algebras

Białkowski–Erdmann–Skowroński, *Deformed preprojective algebras of generalized Dynkin type* (2007), §3, use the same familiar local return algebras

```text
R(D_n)=k⟨x,y⟩/(x²,y²,(x+y)^(n−2)),
R(E_n)=k⟨x,y⟩/(x²,y³,(x+y)^(n−3)).
```

Lemma 3.1 identifies them as exceptional vertex corners of preprojective algebras. Higher radical terms are inserted in the relation at that vertex. This is a direct constructional antecedent for concentrating corrections in a star corner and an appropriate related-work citation alongside Schedler's exact ordinary trace calculations.

There is a significant scope qualification. Białkowski's arXiv:2006.15405v2, Remarks 1.5(b)–(c), explicitly records that the original E-type definition omitted the admissibility condition

```text
(x+y+f(x,y))^(n−3)=0  in R(E_n).
```

The same source's Theorem 1.6 proves that the corrected E₇ and E₈ deformed preprojective algebras are isomorphic to the ordinary ones in characteristic different from two. Białkowski's arXiv:1802.04679v1 proves the corrected E₆ rigidity result in all characteristics. References to the original deformation class should include the correction; the original definition and its consequences must not be transferred unchanged.

These are related results, not a replacement for the manuscript's periodic mesh calculation. The manuscript also involves translations, diagram twists, compatibility around the quotient, and the existence of a brick in the originating module category. Arbitrary higher mesh terms are not automatically admissible preprojective deformations. Conversely, a rigidity result for these admissible field-valued deformations does not make the ordinary integral HH₀ torsion vanish.

### Bockstein and associative integration

Gerstenhaber–Schack, *Relative Hochschild cohomology, rigid algebras, and the Bockstein* (1986), §§4–5, already connect additive cohomology, multiplicative deformation data, Witt vectors, and Bockstein obstructions. Theorem 4.6 even uses surjectivity of a Bockstein to control multiplicative cohomology. Thus the broad idea of using integral/Bockstein information in associative deformation theory needs credit.

Their incidence-algebra construction treats multiplicative coefficients of the existing nonzero products. The manuscript's central task is to represent residual classes by corrections to zero products. No checked theorem in that source supplies the specialized integral partial lift or the modulo-four coverage argument. This is a related method, with a concrete distinction, rather than an exact theorem match.

## 5. Contribution map and attribution priorities

| Part of the manuscript | Present literature position |
|---|---|
| Multiplicative bases; standardness away from two | Classical BGRS results |
| Graded mesh realization and projective-mesh standard form | Iyama and Bretscher–Gabriel antecedents established in the first audit |
| Span/stem product, intrinsic recovery, associativity | Exact classical construction, BGRS §9.1 |
| Characteristic-two mixed products and ray-preserving binary forms | Exact classical construction and classification, BGRS §§9.2–9.6 |
| Algebraic interpolation from the standard form to a chosen mixture | Explicit BGRS §9.7 predecessor |
| Ordinary integral ADE trace groups and star corners | Schedler exact tables; also the established preprojective-corner literature |
| Formal positive-degree Hochschild comparison with the module generator | Graded consequence of classical comparison spectral sequences |
| Same indecomposables and Auslander–Reiten quiver as the standard form | Classical comparison, including Bautista–Salmerón |
| Integral indicator equations on all active zero pairs | Particular formulation/proof to compare; neither a new binary-form classification nor an established exact parameter dictionary |
| Twisted traces plus sheet restrictions and brick exclusions | More specialized than ordinary trace tables; exact priority unresolved |
| Integral partial derivation lifts and coverage modulo four | Strongest candidate for a distinct proof mechanism; exact priority unresolved |
| Loop-free standardness | Known consequence; the supplement supplies a different route and finer coefficient information |

The urgent manuscript corrections are local attribution at the stem-product proposition and final family, replacement of the incomplete historical comparison table, and a related-work discussion that includes the Hochschild and preprojective-deformation sources above. A self-contained proof can still be valuable; self-contained presentation is compatible with precise credit.

The mathematical positioning should separate three claims: the final theorem is classical; substantial constructions in the proof are classical; the particular synthesis and some integral intermediate arguments may be new. Only the first two are established by direct source matches here. A priority claim for the third needs an exact statement and further targeted comparison, not a claim that the construction had no precedent.

## 6. Source locators and limits of the inspection

Primary source passages inspected:

- Bautista–Gabriel–Roiter–Salmerón, *Representation-finite algebras and multiplicative bases*, Invent. Math. 81 (1985), 217–285, [DOI](https://doi.org/10.1007/BF01389052): §§9.1–9.7, printed pp.268–271. The full formulas and theorem statements were checked on original-page images, PDF pages 52–55. Local derivative: `references/derived/text/bgrs-section9.ocr.txt`; images: `references/derived/pages/bgrs-stem-forms-audit/`. Earlier singular-path passages in §§2.4–2.5 were also compared.
- Bongartz, *On representation-finite algebras and beyond*, [arXiv:1301.4088v2](https://arxiv.org/abs/1301.4088v2): source §§2.3 and 3.7, especially the characteristic-two theorem at lines 750–780.
- Bongartz, *On representation-finite selfinjective algebras, coverings, multiplicative bases …*, [arXiv:2305.17418v1](https://arxiv.org/abs/2305.17418v1): source §§8.1–8.2, lines 1820–1960, and §9.5, lines 2295–2337.
- Bongartz, *On mild contours in ray categories*, [arXiv:1201.1434v2](https://arxiv.org/abs/1201.1434v2): introduction and structure/disjointness theorem statements, source lines 176–237.
- Buchweitz–Liu, *Hochschild cohomology and representation-finite algebras*, Proc. London Math. Soc. (3) 88 (2004), 355–380, [DOI](https://doi.org/10.1112/S0024611503014394): Proposition 3.9 and Theorem 3.10, printed pp.374–375, visually checked on PDF pages 20–21. Local derivative: `references/derived/text/buchweitz-liu-hochschild-representation-finite.txt`. Cartan–Eilenberg is credited through this source; its original book passage was not inspected.
- Buchweitz, *Morita contexts, idempotents, and Hochschild cohomology—with applications to invariant rings*, [arXiv:math/0301347v1](https://arxiv.org/abs/math/0301347v1): §4, especially source lines 1795–1848. Its corner map is relevant; its separate ungraded range theorems are not claimed to apply automatically.
- Bautista–Salmerón, *On non-standard algebras and their representations*, Arch. Math. 56 (1991), 16–34, [DOI](https://doi.org/10.1007/BF01190077): §§1.8–1.10, printed pp.19–20; conclusion and applicability visually checked on PDF page 5. Local derivative: `references/derived/text/bautista-salmeron-non-standard-algebras.txt`.
- Białkowski–Erdmann–Skowroński, *Deformed preprojective algebras of generalized Dynkin type*, Trans. Amer. Math. Soc. 359 (2007), 2625–2650, [DOI](https://doi.org/10.1090/S0002-9947-07-03948-7): §3, p.2631, visually checked on PDF page 7. Local derivative: `references/derived/text/bialkowski-erdmann-skowronski-deformed-preprojective.txt`.
- Białkowski, *Deformed preprojective algebras of Dynkin type E₆*, [arXiv:1802.04679v1](https://arxiv.org/abs/1802.04679v1): main theorem and admissibility definition, source lines 178–235. *An algorithm for the periodicity of deformed preprojective algebras of Dynkin types E₆, E₇ and E₈*, [arXiv:2006.15405v2](https://arxiv.org/abs/2006.15405v2): source lines 460–577, particularly the correction and theorem.
- Gerstenhaber–Schack, *Relative Hochschild cohomology, rigid algebras, and the Bockstein*, J. Pure Appl. Algebra 43 (1986), 53–74, [DOI](https://doi.org/10.1016/0022-4049(86)90004-6): introduction, §4, Theorem 4.6 and the opening of §5; local derivative `references/derived/text/gerstenhaber-schack-relative-hochschild-cohomology.txt`.

The BGRS forward-citation query retrieved all pages reported by both enabled providers: 183 Semantic Scholar entries and 150 OpenAlex entries, merged into 196 records. Titles were screened for relevant later work; this is discovery coverage, not a claim that 196 papers were read. The useful direct comparisons are documented above. Riedtmann's *Degenerations for nonstandard algebras* (2002) was identified as a further module-degeneration source, but its full text was not checked and no theorem from it is used.

The remaining questions are specific: compare the integral partial-lift argument with later derivation/cohomology work; identify the precise relation between indicator cocycle classes and Riedtmann-contour parameters; and compare the twisted periodic calculations with the stable-block and corrected deformed-mesh literature at the level of exact hypotheses. The inspected sources establish the principal attribution corrections now; they do not certify exhaustive priority.

## Canonical implications

The thread's attribution map now records BGRS's full intrinsic stem construction, characteristic-two mixture classification, and explicit interpolation family as classical predecessors. The earlier unresolved attribution of the intrinsic formula is resolved at proved/literature after the dictionary in §1. The graded comparison in §3 is a proved/agent formal deduction with its hypotheses displayed, not a new-priority claim.

No live manuscript or claim-catalog statement is edited. The broader all-degree comparison belongs here as a reusable explanation of a proof step; the thread's strongest-current-claim catalog need not duplicate it.
