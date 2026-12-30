# Rigid solid lattices: bounded review and prior-art boundary

Date: 2026-10-03T10:55:39+09:00
Agent: Codex (GPT-6)

Scope: the precise finite-dimensional hereditary-rigid theorem, its covers,
and the exceptional-chain interpretation. No new target or Artin-base
finiteness extension is launched.

## 1. Present assessment

The best supported description is an **overlooked elementary consequence
in this project**, whose exact published lattice statement was not located
in the bounded source check. It is not identified as an existing named
theorem, and absence from this check is not a novelty claim.

The September rigid-hereditary note already supplies rigidity of solid
parts, the hereditary submodule/quotient Ext lemma, and the exceptional
types of brick chain filtrations. The September compatible-cut note
already supplies refinement through specified Hom-compatible cuts.
The missing elementary connection was:

    U<=V solid in rigid M
    => V rigid
    => Ext^1(U,V/U)=0
    => Hom(U,M/V)=0
    => torsion-generated join and dual meet have their universal properties.

The September note's contrary sentence after formula (c) obscured this
connection. Correcting it turns the exceptional-filtration result into a
statement about EVERY maximal chain and EVERY cover of intrinsic Sol(M).
The exceptional-factor conclusion itself is not a new discovery of this
October cycle.

The [central proof](2026-10-03-103513-rigid-hereditary-solid-lattices-and-exceptional-covers.md)
now spells out retention of each prescribed cut in Ringel's filtration.
It also uses the shorter direct proof of cover rigidity: B is both a
submodule and a quotient of rigid F in Filt(B), so Ext^1(B,B)=0.

## 2. Reported bounded independent check

Dot reports confirmation of the hereditary-rigid core theorem, both
operation formulas, complete-chain cut retention, rigid homogeneous covers,
and the rigid A3 boundary example. The
preserved inbound report
does NOT establish novelty, formal verification, or owner checking.
The constructing-agent result remains proved/agent with this reported
bounded check; the reviewer's identity was not supplied.

For the additional split-path-algebra assertion End(B)=k, the reviewer
reports checking the statement in the indexed primary source at p.463;
direct scan verification was blocked, and the underlying stone-theorem
proof was not independently audited. Separately, the constructing agent
previously rendered and visually read that page locally. These are
different provenance statements; neither is an audit of that literature
proof.

Finite-dimensional algebras over arbitrary fields remain the recorded
scope. The separate general-Artin finiteness claim is not imported.

## 3. Exact nearby sources and what each does

All TeX locators below are under references/items/arxiv/<id>/source/.

1. **The owner's September repository analysis.**
   [2026-09-06 rigid-hereditary note](2026-09-06-180926-rigid-hereditary-brick-chain-filtrations.md),
   Theorem (1),(3), proof Sections 1 and 3: algebraically closed k,
   A=kQ finite acyclic, M possibly decomposable. It already proves
   rigid solid cuts/intervals and exceptional brick-chain factors with
   forward Hom/Ext orthogonality. It does not state lattice existence;
   its incorrect sentence after (c) is explicitly corrected.
   The [September compatible-cut note](2026-09-05-101536-compatible-cuts-and-extension-refinements.md),
   Section 1, proves retention of arbitrary compatible cuts using Ringel.

2. **Enomoto's public finite-observation paper.**
   [arXiv:2609.10217v2](https://arxiv.org/abs/2609.10217v2),
   main.tex 340--395 and 463--499: actual torsion parts and finite-dimensional
   finiteness. These results supply the set and its finiteness, not the
   rigid-module join/meet implication. A focused source search for
   rigid/exceptional and the solid-lattice formulation produced no
   matching theorem; this is a bounded search, not an exhaustive exclusion.

3. **Pavon's torsion parts and interval fibers.**
   [arXiv:2312.04384v1](https://arxiv.org/abs/2312.04384v1),
   torsion-simple.tex 434--465: Hom criterion for fixed-object torsion parts.
   [arXiv:2509.12983v2](https://arxiv.org/abs/2509.12983v2),
   2026-03-06_DetectingDerivedEquivalencesWithTheCHZCriterion.tex
   325--368 and 985--1108: interval fibers and finiteness in particular
   hereditary projective/injective cases. These do not supply the
   intrinsic rigid-M lattice conclusion.

4. **Rigid modules, ICE categories, and exceptional sequences.**
   Enomoto, [arXiv:2005.05536v3](https://arxiv.org/abs/2005.05536v3),
   arxiv-source.tex 469--496: Fac(P) intersect Sub(P)=add(P) for rigid
   P over a hereditary artin algebra; this is image closure.
   Lines 595--620 discuss torsion generation. Section 5, 821--871,
   constructs a hereditary wide envelope in which P is tilting and
   derives properties of cok(P). These statements classify categories
   associated to a rigid generator, not the actual submodule inclusion
   order of its torsion parts. They cannot be substituted for submodule
   closure of add(P), which our rigid A3 example disproves.

5. **Ringel's filtration and exceptional-module results.**
   [arXiv:2411.18427v4](https://arxiv.org/abs/2411.18427v4),
   bricks5.tex 1446--1462, 1607--1655: homogeneous-type uniqueness and
   complete-chain filtrations. Section 12.11, 1829--1840, explicitly
   relates Schofield induction to special TWO-STEP filtrations of
   exceptional bricks over algebraically closed fields. It does not
   assert the actual solid-lattice theorem for all rigid modules.
   [arXiv:2606.27879v1](https://arxiv.org/abs/2606.27879v1),
   complexity.tex 95--155, discusses minimal brick-chain length and
   label-finiteness questions; the focused rigid/lattice source screen
   did not supply the target theorem.

6. **A close elementary Ext argument already in the literature.**
   Asai--Iyama--Mousavand--Paquette,
   [arXiv:2506.13602v2](https://arxiv.org/abs/2506.13602v2),
   Second_version,_uploaded_on_arXiv__August_27,_2025_.tex 747--762:
   in the proof that a functorially finite brick-splitting torsion pair
   over a hereditary algebra is splitting, a brick X is embedded into
   an Ext-projective object Y of Filt(X), and hereditary Ext-surjectivity
   proves X rigid. This is a nearby use of the same elementary
   homological mechanism, not an identification of Sol(M) as a lattice.
   Its full-scope theorem is not used to enlarge our field hypotheses.

The stone statement for End(B)=k is the known separate input in
Happel--Hartlieb--Kerner--Unger, Comment. Math. Helv. 71 (1996), p.463,
[DOI 10.1007/BF02566431](https://doi.org/10.1007/BF02566431).
It assumes a path algebra and indecomposable rigidity; applying it to
cover brick B is legitimate. It does not assert End(M)=k for rigid M.

## 4. Search boundary

The earlier two-provider forward-citation screen of Pavon returned three
distinct leads, with its exact scope recorded in the central proof note.
A new screen of Ringel 2411.18427 on 2026-10-03 returned six Semantic
Scholar citations and zero OpenAlex citations, with both providers
paginated successfully (temporary 429 responses were retried by the helper).

The six leads were Enomoto 2609.10217, Wang 2608.00395,
Asai--Iyama--Mousavand--Paquette 2506.13602, Mousavand--Paquette
2508.11789, Nasr-Isfahani 2511.12198, and Mousavand--Paquette
2311.14863. The source comparisons above cover the closest candidates.
The remaining local sources received focused keyword screening only,
not a full theorem-by-theorem audit. Targeted public exact-phrase
searches returned predominantly unrelated lexical matches and are not
negative evidence.

Citation graphs and keyword screening cannot certify absence or priority.
No claim of a new published-theorem-level discovery is made. The durable
mathematical gain is the concise intrinsic lattice criterion for this
natural class, together with explicit limits on its lattice identities.

## Canonical implications

Keep Claim 37 at proved/agent with the exact reported bounded-review
scope. Simplify its linked cover proof and make cut retention explicit.
The overview should foreground the positive result and the rigid A3
limit, while describing the exceptional-chain interpretation as building
on the September note. No other conjecture or manuscript is opened.
