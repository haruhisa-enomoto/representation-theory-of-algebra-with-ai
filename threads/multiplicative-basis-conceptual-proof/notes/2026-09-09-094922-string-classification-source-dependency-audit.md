Date: 2026-09-09T09:49:22+09:00
Agent: Codex; audit by independent subagent extension_criterion_audit

Original audit date: 2026-09-09T09:43:55+09:00
Agent: Codex, independent subagent extension_criterion_audit

# Source-dependency audit of the string/band classification

The classification input passes this dependency audit for the finite-dimensional monomial string algebras used in `barbell-whole-ext-counterexample.md`, over an algebraically closed field of arbitrary characteristic. The inspected proof branch does not import a general multiplicative-basis existence theorem, standardness, no-gap, Brauer–Thrall II, or a ray-category covering theorem.

Two distinctions must remain explicit. Butler–Ringel (1987) states the general string-algebra classification and the general detector proposition. Ringel (1975) supplies the detailed version of the method for two square-zero operators, rather than a verbatim proof for every string algebra. Also, Ringel uses the standard splitting of the regular part of a finite-dimensional linear relation without proving that linear-algebra theorem. Neither qualification is a characteristic restriction or an excluded representation-theoretic dependency.

This is a source-dependency audit. It does not audit the new Hom/Ext counterexample argument, prove its minimality, or independently reconstruct the complete detector proof for all string algebras.

## Exact sources and locators

1. M. C. R. Butler and Claus Michael Ringel, *Auslander-Reiten sequences with few middle terms and applications to string algebras*, Communications in Algebra 15(1–2) (1987), 145–179.

   Source original: `[local literature archive: br/butler-ringel/Auslander-Reiten-sequences-with-few-middle-terms-and-applications-to-string-algebras.pdf]`.

   Reused derivative: `references/derived/text/butler-ringel-string-algebras.txt`, with its adjacent `.metadata.json`. Printed page p corresponds to PDF page p−144. The relevant passages are §3, printed pp.156–163: conventions on p.156; hypotheses on p.157; words and primitive cyclic words on pp.158–159; constructions on pp.160–161; completeness theorem on p.161; detector definitions and proposition on pp.162–163. The source's bibliography identifies [Ri1] on printed p.179.

2. Claus Michael Ringel, *The Indecomposable Representations of the Dihedral 2-Groups*, Mathematische Annalen 214 (1975), 19–34, [doi:10.1007/BF01428252](https://doi.org/10.1007/BF01428252).

   Source original: `[local literature archive: r/ringel_cm/the-indecomposable-representations-of-the-dihedral-2-groups.pdf]`.

   Reused derivative: `references/derived/text/ringel-indecomposable-dihedral-2-groups.txt`, with its adjacent `.metadata.json`. A second existing derivative, `ringel-dihedral-two-groups-1975.txt`, has the same original; it was not necessary to prepare the paper again. Printed page p corresponds to PDF page p−18.

   I read the complete classification branch, §§1–7, printed pp.19–30. Section 8 concerns the dihedral-group application and is not needed. The sole bibliography entry on p.34 is Gelfand–Ponomarev's Lorentz-group paper, cited for the method and its history.

## What Butler–Ringel supplies

The definition on p.157 assumes a quiver with zero relations, at most two incoming and at most two outgoing arrows at every vertex, at most one permitted continuation on either side of any arrow, and the stated bounds on nonzero paths. These are hypotheses on a given monomial presentation. They do not assert or require that an unknown algebra can first be put into this form.

The candidate's explicit algebra satisfies these conditions: its only nonzero paths of length two, in the candidate's traversal convention, are alpha beta and gamma delta; longer paths vanish. Adding alpha beta or gamma delta as a zero relation preserves the conditions. This observation only checks applicability of the source definition, not the candidate's separate minimality proof.

The construction on p.160 gives one basis position per vertex visited along a finite word, hence total dimension l+1 for a string of l letters. The construction on pp.160–161 uses one copy of a parameter space at each position of a primitive cyclic word, with identity maps and one invertible parameter map or its inverse. The theorem on p.161 states completeness by string modules and band modules, with the indicated choices of representatives.

For the candidate's use, this gives the precise dichotomy needed: every finite-dimensional indecomposable is a string or a band, and there are only finitely many string modules of any specified total dimension for a finite quiver. The latter follows directly from the finite alphabet and the length formula. The source does not by itself say that specified arrows in an arbitrary band are invertible; that further fact must be proved from the words for the particular algebra, as the candidate attempts separately.

On p.163, the detector proposition states that the reconstruction functors S_i and detector functors F_i satisfy F_i S_i≅id, F_j S_i=0 for i≠j, local finiteness and reflection of isomorphisms, and the existence of maps S_i F_i(M)→M that become isomorphisms under F_i. Their direct sum is then an isomorphism onto M. This is the stated completeness mechanism.

The paper explicitly directs the reader to the Gelfand–Ponomarev method as presented in [Ri1]. It does not print a separate line-by-line proof of the general detector proposition. Its earlier discussion of other methods, including covering theory, is not an input to the detector branch on pp.162–163.

## The inspected Ringel proof branch

The following is the actual dependency chain in Ringel, rather than an inference from the paper's title or bibliography.

- Printed pp.19–21, §1: the objects are finite-dimensional modules over K⟨X,Y⟩/(X²,Y²), equivalently two square-zero operators. String and cyclic constructions are given explicitly, followed by the classification theorem.
- Printed p.21 and the top of p.22, §2: finite-dimensional linear relations, their regular parts, and a dimension inequality for a square-zero operator. The inequality is proved by induced vector-space isomorphisms and inclusions of subspaces.
- Printed pp.22–25, §3: an abstract detector/reconstruction lemma is proved by taking the finite direct sum of the detecting pieces. Word-defined subspaces are organized into filtrations, elementary intervals are shown to be disjoint, and the string and cyclic detector quotients are defined.
- Printed pp.25–27, §4: the values of the detectors on string modules are checked using the displayed homogeneous decomposition. The lifting proposition on p.27 constructs maps from the reconstructed string pieces by choosing vectors representing the detector quotient.
- Printed pp.27–28, §5: cyclic-word comparisons compute the detectors on band modules. The lifting proposition on p.28 uses the regular part of the corresponding linear relation to construct the map from the reconstructed band piece.
- Printed pp.29–30, §6: finite-dimensionality makes only finitely many filtration factors nonzero. This forces any infinite word with a nonzero detector quotient to be periodic. The square-zero dimension inequality rules out a nonperiodic initial segment, and the regular-part splitting handles the remaining interval-cover assertion.
- Printed p.30, §7: representatives of word classes are selected, and the preceding calculations give the hypotheses of the abstract lemma from p.22. This finishes the classification proof.

The word “cover” in §6 refers to coverage by intervals in filtrations of a vector space. It is not a covering theorem for algebras, ray categories, or representation categories. The periodicity argument uses finite dimension and the explicit operator relations, with no no-gap or Brauer–Thrall input.

Ringel describes the Gelfand–Ponomarev and Gabriel methods in the introduction, then supplies this proof. It is therefore unnecessary to import a separate Gelfand–Ponomarev classification theorem as an unexplained hypothesis of the inspected branch. Butler–Ringel's mention of other generalizations, including [DF], does not make them an additional input to the particular detector presentation checked here.

## The linear-algebra endpoint

At printed p.21, Ringel defines, for a relation C⊆V×V,

C′=union over n of C^n(0),   C″=intersection over n of C^n(V).

He uses the result that the regular part splits off: there is a decomposition V=U⊕W compatible with C such that the restriction to U is the graph of an automorphism and C′⊕U=C″. The induced automorphism on C″/C′ is used in the band detector and lifting argument, and the accompanying statement for C and C^−1 is used again on p.30.

Ringel states that this lemma follows from normal forms of linear relations; he does not prove the normal-form theorem or supply a separate reference for it. This is a genuine retained dependency, not a proof supplied by the present audit. It is the standard finite-dimensional linear-relation or matrix-pencil splitting result, valid over any field. Its statement involves vector spaces and a single linear relation, with no unknown algebra presentation, multiplicative basis, standardness, no-gap assertion, Brauer–Thrall theorem, or ray-category machinery.

Accordingly, this report certifies the absence of the excluded dependencies on the identified branch. It does not label that branch as a completely self-contained proof starting from vector-space axioms alone.

## Field and handedness checks

Ringel's first sentence on printed p.19 begins with an arbitrary field K, and the classified category is explicitly finite-dimensional over K. Characteristic two first enters the subsequent paragraph connecting this operator algebra to dihedral 2-group algebras. It is not imposed on the operator classification or its proof in §§1–7.

Butler–Ringel's parameter category is that of finite-dimensional vector spaces with an automorphism, or finite-dimensional k[T,T^−1]-modules. Its §3 imposes no characteristic restriction. Algebraic closure specializes indecomposable invertible parameters to Jordan blocks with nonzero eigenvalue; this specialization is valid in every characteristic. The sign functions used to order words are combinatorial labels, and the dimension inequalities are integer inequalities. No division by two or characteristic-dependent semisimplicity theorem appears on this branch.

Butler–Ringel works with quiver representations and explicitly relates these to modules over its opposite-quiver path convention on p.156. Ringel uses operators acting from the left. The candidate uses right modules and traversal-order path products. Applying the classification to the same quiver representations, or equivalently passing to the opposite algebra when necessary, transports the theorem to that convention. This changes word-order notation, not dimensions or the fact that the blocks used along a band are invertible.

## Inspection limits and artifact provenance

I read Butler–Ringel's relevant §3 passages from the existing page-delimited derivative and visually verified printed pp.157,160–163, including the hypotheses, constructions, theorem, and detector proposition. I read Ringel's entire printed pp.19–30 from its existing derivative and visually verified pp.19,21,22,27–30. These latter scans cover the field convention, the regular-relation lemma, the detector lemma and dimension inequality, both lifting propositions, periodicity and interval coverage, and the final assembly. Other pages in the branch were read through the derivative; no claim of a visual check of every printed line is made.

I did not fetch either original or rerun text extraction. Newly rendered images are under:

- `references/derived/pages/ringel-1975-string-classification-audit/`: PDF pages 1,3,4,9,10,11,12, using `uv run python tools/render_pdf_pages.py` with `--pages 1,3,4,9,10,11,12 --dpi 125` and the Ringel original listed above.
- `references/derived/pages/butler-ringel-string-classification-audit/`: PDF pages 18,19, using the same helper with `--pages 18,19 --dpi 125` and the Butler–Ringel original listed above.

The original catalog query missed Ringel because the selected external record carried the PDF metadata title “Mathematische Annalen.” I corrected the ignored external records `ringel-indecomposable-dihedral-2-groups.json` and `butler-ringel-string-algebras.json` using the scanned bibliographic identities, added the new image locators, and ran `uv run python tools/reference_metadata.py --item external:ringel-indecomposable-dihedral-2-groups` to refresh the catalog. A repeated author/title lookup now finds Ringel correctly. The duplicate Ringel derivative and its separate record were left intact.

No canonical mathematical file or candidate proof was changed, and no data/ output was produced. The new counterexample's final mathematical verdict belongs to its separate proof audit; the stated classification input is usable with the source scope and limits recorded here.

Durable counterexample proof: [2026-09-09-094922-a-nine-dimensional-counterexample-to-whole-ext-detection.md](2026-09-09-094922-a-nine-dimensional-counterexample-to-whole-ext-detection.md). Mathematical and source verdicts are combined there, with the stated inspection limits and the requested notation repairs preserved.
