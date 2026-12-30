# Targeted proof comparisons, terminology, and deformation parameters

Date: 2026-10-03T22:25:56+09:00
Agent: Codex (GPT-6)
Status: source-checked literature comparison; the natural-system dictionary and parameter-space deductions below are proved/agent. No manuscript edit or change to the main theorem's evidence status.

The targeted comparison confirms that established terminology should replace several manuscript terms. It also identifies a closer methodological predecessor in Riedtmann's proof than a citation to her classification alone would convey. The specialized integral lifting theorem remains a possible distinct contribution; neither its priority nor an explicit identification of its selected parameters with classical contours is established here.

This note continues the [stem-product comparison](2026-10-03-210634-stem-products-and-literature-position.md) and concerns the same 79-page manuscript snapshot. It assumes basic familiarity with ray categories and Hochschild cohomology. Unless otherwise specified, k is algebraically closed, A is basic and representation-finite, P is its ray category, and A₀=kP. Composition is read left to right. The parameter discussion concerns the characteristic-two part of the manuscript.

## 1. Terminology: exact replacements and distinctions

The source comparisons support the following changes.

| Manuscript expression | Established usage or proposed wording | Exact qualification |
|---|---|---|
| span product | stem product | Exact construction, including intrinsic recovery and associativity: BGRS §9.1. “Span” can explain the generated subbimodule, without naming a second product. |
| cyclic at the source | cotransit | A morphism generates a bimodule cyclic under its source endomorphism ring. |
| cyclic at the target | transit | The corresponding target-endomorphism condition. |
| cyclic at both endpoints | bitransit | Both preceding conditions. |
| whole ray | ray generating the entire endpoint Hom bimodule | Prefer the defining phrase or “generating ray.” No exact established one-word synonym was verified. |
| depth j in q_x^j f | endpoint layer j | Classical depth is the largest n for which a morphism belongs to radⁿ, which need not equal this local exponent. |
| high vertex, meaning local length at least three | vertex of local length at least three | Riedtmann uses “high” for the two fork vertices of D_n. These are different properties. |
| primitive root, meaning a vertex with primitive local weight | vertex with primitive local weight | Avoid an unnecessary collision with root terminology in this Dynkin setting. |

Bongartz, [arXiv:1301.4088v2](https://arxiv.org/abs/1301.4088v2), §2.3, gives the transit/cotransit/bitransit definitions; [arXiv:1201.1434v2](https://arxiv.org/abs/1201.1434v2), §1, also gives the distinguished Hom generators and the term “deep.” The handedness above translates their convention into the manuscript's left-to-right composition. For a whole ray r:x→y, being cyclic at x therefore means cotransit and being cyclic at y means transit. Bautista–Salmerón, *On non-standard algebras and their representations*, §1.4, uses categorical radical depth.

The manuscript's types L, R, B are relative to a fixed weight χ: they specify whether the source and target actions of that particular character survive. They must not be replaced mechanically by cotransit, transit, and bitransit, which concern cyclicity of a generated bimodule. A useful revision would first introduce the classical terminology, then explain the additional character-dependent distinction. Likewise, “ordinary arrow” can be explained as an irreducible morphism of P, retaining a qualifier only when needed to distinguish it from an Auslander–Reiten arrow.

## 2. Three different parameter objects

Write r*s for the stem product. The manuscript uses the active zero pairs

```text
Z = {(r,s) : rs=0 and r*s≠0}.
```

Its cocycle equations identify coefficients on certain pairs. Let ℰ be the resulting set of equivalence classes. For E∈ℰ, the indicator μ_E sends (r,s)∈E to r*s and is zero on the other basis pairs. Put

```text
V = ⊕_{E∈ℰ} k μ_E ⊂ Z²(A₀).
```

Here Z² denotes Hochschild two-cocycles, and B² below denotes two-coboundaries. Every indicator has a positive weight. The manuscript's coverage result says exactly that the map

```text
q : V → HH²(A₀)_{>0},       v ↦ [v]
```

is surjective. Consequently there is an exact sequence

```text
0 → V∩B²(A₀) → V → HH²(A₀)_{>0} → 0.
```

This is the first distinction: an indicator is an actual multiplication correction; a Hochschild class is its first-order deformation class after changes of basis. The number of all indicator variables need not equal the dimension of positive HH². The displayed sequence is a formal deduction from coverage, rather than an additional classification theorem.

The redundancy is visible in the manuscript's own Example `ex:zero-product-fibre`. Take arrows α:b→c and β:c→a, a loop q at c, and relations

```text
q²=0,       αβ=tαqβ.
```

Set α′=α−tαq. Then α′β=0 and α′q=αq, with inverse α=α′+tα′q. Every fibre is isomorphic to the t=0 fibre, including t=1. Infinitesimally, the indicator is dδ with δ(α)=αq and δ zero on the other basis vectors. Thus even a visibly changing zero-product coefficient can carry no deformation class. This example illustrates redundancy; no new representation-type assertion is needed for it.

There is a smaller, selected family in the proof. The manuscript computes positive HH² as a sum of one-dimensional residual lines with distinct independent characters χ_i. Coverage permits selection of an E_i whose class is nonzero on each line. For these selected indicators, the subsequent normalization proves that their map to the manuscript's residual mesh coordinates is diagonal, F_i(t)=a_i t_i with a_i≠0. Thus correspondence with the paper's mesh parameters is already established; it should not be described as wholly unknown.

The second distinction is with the classical contour classification. Let C be the set of Riedtmann contours of P. BGRS §9.6 classifies marked characteristic-two forms by subsets N⊂C, equivalently binary vectors in {0,1}^C. Forgetting the marking introduces the action of Aut(P). This is a set of isomorphism classes, not the cocycle space V or the tangent space HH².

Since every fibre of the indicator family has ray category P, classical classification assigns it a subset of C. What is not supplied by the present manuscript or these comparisons is an explicit formula for that assignment in indicator coordinates, or a proved matching E_i↔C for the selected indicators. Such a dictionary requires comparing the exceptional contour correction cocycles with [μ_E], together with the changes of basis used in the marked classification. One must establish any necessary independence and coverage, not infer them from the existence of nontrivial field fibres. A set of binary isomorphism classes has no automatic tangent-space interpretation.

The paper can therefore be precise without resolving this additional dictionary: the full affine family contains redundant coordinates; its selected subfamily realizes all residual mesh parameters; its resulting marked algebras belong to the already classical contour classification.

## 3. Riedtmann already uses successive corrections and a parity obstruction

The primary source is Riedtmann, *On stable blocks of Auslander-algebras*, Trans. Amer. Math. Soc. 283 (1984), 485–505, [DOI:10.2307/1999143](https://doi.org/10.2307/1999143). The targeted reading extended the existing introduction extract to the proof, §§3.3–3.9. Load-bearing statements on printed pp.487, 492, and 505 were checked visually in the original PDF.

There are three concrete overlaps.

1. In the D_n case, her §2, p.487, takes the relevant deck transformation τ^r for odd r, or τ^rΦ for even r, and allows indices 0≤c≤floor((n−3−r)/(2r)). The extra path has length 2(2c+1)r+2. The manuscript's candidate degree equation is j=1+(2t+1)s≤n−2, with correction degree 2j. Substitution s=r and t=c gives exactly that range and degree list in the matching parity cases. This identifies the candidate degrees; the corrections are written at different mesh rows, so equality of representatives would require transporting the row relations.
2. Section 3.3 constructs well-behaved functors by successive higher-radical corrections, improving compatibility with the deck transformation. Sections 3.6 and 3.8 concentrate errors at specified fork meshes and distinguish what can be removed outside characteristic two. Successive arrow correction is therefore an explicit antecedent of the paper's mesh-normalization mechanism.
3. Section 3.9, p.505, writes corrected arrows as Fa=a+μ(a)v_a. The mesh equations impose homogeneous sums of the μ(a), except that an exceptional equation has an additional 1. Each coefficient occurs twice across the equations; summation in characteristic two yields a contradiction. This is a direct coefficient-and-parity obstruction argument, not merely a statement of the resulting classification.

The manuscript imposes an additional deletion-brick restriction N=n−2<2s. This leaves only t=0 among those candidate D_n corrections, when s+1≤N<2s. That restriction should be stated separately from the classical candidate list. Likewise, Riedtmann's proof does not directly supply the manuscript's full ordinary integral twisted-trace calculation, its natural coefficient models, or the theorem lifting the Leibniz equations on nonzero ray products.

**Revision consequence.** Cite Riedtmann at the D_n correction list and the normalization discussion, expressly crediting the successive-correction and characteristic-two parity mechanisms. Reserve claims of distinction for the exact integral calculations, hypotheses, and support-transfer argument that have actually been compared.

## 4. The nonzero-product equations fit established cohomology with natural coefficients

Kostin–Novikov, *Semigroup cohomology as a derived functor*, Filomat 15 (2001), 17–23, [arXiv:0802.4414v1](https://arxiv.org/abs/0802.4414v1), §2, defines natural systems on the factorization category of the nonzero elements of a semigroup with zero. Cochains are indexed by tuples with nonzero total product and take values in the coefficient group attached to that product. Their differential has the usual outer actions and interior multiplication terms.

The category version gives an exact interpretation of the manuscript's equations. Fix a character χ. For a nonzero ray r, assign the degree-ℓ(r)+χ part of the corresponding integral Hom space; call this group Dχ(r). In the manuscript's setting it is either zero or the rank-one group generated by the successor r⁺. A nonzero factorization r↦arb acts by u↦aub. Associativity makes these maps a natural system. At identities, use the corresponding local homogeneous component, while normalizing one-cochains to vanish on identities.

For any abelian group M, a normalized one-cochain with coefficients Dχ⊗M is precisely a set of coefficients d_r∈M on shiftable rays. On a nonzero product rs=t, its cocycle equation is

```text
d_t = ε_L d_r + ε_R d_s,
```

where each ε is 1 or 0 according as that successor substitution survives or vanishes. These are exactly the defining relations of the manuscript's group Gχ. Hence

```text
Hom_Z(Gχ,M) ≅ normalized Z¹(P,Dχ⊗M).
```

This is a direct, proved/agent dictionary using the source's coefficient formalism; the source states it for semigroups, and the category formulation here follows from the displayed factorization maps. It is a statement about one-cocycles, not H¹: no quotient by inner coboundaries has been taken.

Novikov's survey *0-Cohomology of semigroups*, [arXiv:0803.1119v1](https://arxiv.org/abs/0803.1119v1), §§7–8, discusses the same natural systems and explicitly raises the relationship with BGRS and Hochschild cohomology of contracted semigroup algebras. This connection deserves a remark in the paper; these sources were absent from the earlier comparison.

The coefficient system Dχ is generally nonconstant, with some transition maps zero. BGRS's vanishing theorem with constant coefficients does not by itself establish freeness of Gχ. Nor does a theorem for 0-free monoids automatically apply to a ray category with nonzero relations. The useful specialized assertion remains the manuscript's freeness and lifting result, with its centralizer and crown proof, rather than a claim that nonzero-product cocycles themselves constitute a new cohomology construction.

## 5. A partial lift is different from an integrable derivation

Linckelmann, *Integrable derivations and stable equivalences of Morita type*, [arXiv:1506.04676v1](https://arxiv.org/abs/1506.04676v1), introduction and §2, discusses derivations arising from automorphisms congruent to the identity and coefficient-reduction connecting maps from HH¹ to HH². These provide established context for the Bockstein operation used in the manuscript. Some of his stronger comparison statements assume a separable generic fibre or symmetric algebras; those hypotheses cannot be silently transferred to the general representation-finite algebra here.

The manuscript does something more specific than lifting a derivation as a derivation. It lifts its coefficients so that the Leibniz rule holds on all nonzero ray products. The remaining defect dδ is divisible by two, and the class represented by dδ/2 modulo two can then be supported on zero products. If δ lifted to an actual derivation modulo four, this Bockstein class would instead vanish. Calling the partial lift an “integrable derivation” would therefore obscure precisely the feature used in the proof.

A transparent theorem name is “Integral lifting of the Leibniz equations on nonzero products.” Cite the standard coefficient connecting-map construction separately from the specialized theorem ensuring this partial lift. Gerstenhaber–Schack's Bockstein/Witt-vector discussion, already examined in the preceding note, is another relevant predecessor; the connecting map itself is not a new construction.

## 6. Revision position and comparison limits

The comparisons now justify a concrete revision without a broad priority claim:

- Use stem, transit/cotransit, and other classical terms wherever the definitions coincide; explain the genuinely additional weight-dependent notions.
- Attribute classical products, marked forms, interpolation, trace tables, and the D_n correction mechanism at their points of use. Keeping a self-contained proof does not remove the need for attribution.
- Present the general lemmas supported by the generality audit in the main development, then recover the manuscript's applications as special cases. This follows the owner's approved direction; it does not authorize broader unproved statements.
- Describe the particular integral lifting and zero-product representative argument explicitly, while acknowledging its classical cohomological framework and normalization antecedents.
- State the parameter distinctions in §2. An explicit contour dictionary would improve the comparison, but the already-proved mesh-coordinate correspondence is sufficient for the present assembly. Do not advertise the indicator classes as a new classification of exceptional forms.

The targeted search also inspected the complete returned Gerstenhaber–Schack forward-citation results from Semantic Scholar and OpenAlex: 90 and 75 entries, respectively, merged to 98. This was supplemented by direct searches for partial derivation lifting, category cohomology with zero, and Bockstein deformation arguments. No exact predecessor for the specialized Gχ freeness theorem and its zero-product coverage package was identified in the inspected sources. Citation-provider coverage and these searches are not a proof of priority.

Local source record: new versioned arXiv sources are stored under `references/items/arxiv/{0802.4414v1,0803.1119v1,1506.04676v1}/source/`. Riedtmann's extended proof extract is `references/derived/text/riedtmann-stable-blocks-proof.ocr.txt`; original-page checks are under `references/derived/pages/riedtmann-stable-blocks-targeted/`. Originals were preserved, and PDF derivatives were made with repository tools. These are ignored reference artifacts, not new data certificates.

## Canonical implications

The literature position is sharpened by the Riedtmann method comparison and the natural-system dictionary. Terminology and parameter distinctions above become explicit revision requirements. The ledger links this note; the claim catalog is unchanged because this is an attribution and interpretation checkpoint, not a stronger main theorem. The live manuscript remains unchanged.
