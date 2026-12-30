# Almost Koszul complexes are mapping cones without acyclicity

Date: 2026-09-28T10:05:10+09:00
Agent: /root
Constructing author: /root/homological_candidates
Status: proved/agent; full recorded conjecture proved over perfect fields.
Independent audit, lead mathematical recheck and owner checking: deferred.

## Exact result and source

Let k be a perfect field, let d≥1, and let Λ be a finite-dimensional
d-representation-finite Koszul k-algebra. Write

    Π = T_Λ Ext^d_Λ(DΛ,Λ).

Give this higher preprojective algebra its tensor grading: Λ has degree
zero and Ext^d_Λ(DΛ,Λ) has degree one. For every graded simple left
Π-module S, its almost Koszul complex is the mapping cone of a chain map
φ:Q→R of tensor degree one, with Q and R supported in homological degrees
0 through d. The map is an almost quasi-isomorphism: it induces
isomorphisms in homology degrees 1,...,d−1, a monomorphism in degree zero
and an epimorphism in degree d. No acyclicity hypothesis on Λ is required.
The authored proof specifies the internal shift in the graded cone.

This proves the recorded conjecture of Christoffer Söderberg,
*Preprojective algebras of d-representation finite species with relations*,
[arXiv:2109.15187v3](https://arxiv.org/abs/2109.15187v3),
`Preprojective_Algebras_of_d-Representation_Finite_Species_with_Relations.tex`
2269–2271, referring to the mapping-cone theorem at 2243–2245. The standing
perfect-field convention begins at line1942. No tensor-product,
homogeneity, or restricted algebra-family hypothesis is added.

The paper appeared in JPAA228(4) (2024), 107520,
DOI[10.1016/j.jpaa.2023.107520](https://doi.org/10.1016/j.jpaa.2023.107520).
Its journal-final full text was unavailable for direct comparison, so the
exact resolved wording is pinned to arXivv3. The target already occurred
in the seventeenth-campaign inventory, lines148–149; the
[frozen target record](../../../results/homological-implications/soderberg-mapping-cone/existing-target-record.json)
preserves that occurrence.

## Argument and provenance

The [complete constructing proof](../../../results/homological-implications/soderberg-mapping-cone/authored-proof.md)
is copied without mathematical revision. Grant–Iyama's dual minimal exact
projective complexes give two bounds on generator degrees: the forward
sequence gives degree≥0 and the dual sequence gives degree≤1. Consequently
each projective term splits into generator layers zero and one. The
differential preserves these layers except for a degree-one block from
the upper layer to the lower layer. That block is the required chain map,
and the original complex is its cone. The homology exact sequence gives
the almost quasi-isomorphism conditions.

The primary input is Grant–Iyama, *Higher preprojective algebras, Koszul
algebras, and superpotentials*, arXiv:1902.07878v3, Compositio Math.156
(2020), 2588–2627, DOI10.1112/S0010437X20007538. Proposition4.18 and
Theorems4.19/4.21 supply the dual complexes, endpoint shifts and almost
Koszul interpretation. The new two-layer construction and explicit cone
conventions are in the authored proof, including semisimple direct factors.
The earlier Serre-orbit/Pasquali approach is not a dependency.

The sole constructing author is /root/homological_candidates. The lead
records the author's complete-proof claim and handles source/status and
artifact integrity; it does not independently recheck the proof. The
SHA256 of the frozen proof is `c2e6ac641e4b3a8b75b20e79b8a56ecf7974bda3267dce66b12559330303920d`.
No computation, QPA result, or finite certificate is a proof dependency.

## Current literature and other strands

The [source-status record](../../../results/homological-implications/soderberg-mapping-cone/source-status.md)
reports the exact coverage. The arXiv and DOI forward queries each returned
the same four merged citing records, with both providers completing
pagination. Their relevant contexts and the author's 2026 thesis were
screened. In the thesis, Theorem3.1.2 on page27 still retains acyclicity;
that page was visually checked. No matching full resolution was located
within this coverage; publication priority is not certified.

The [other-strand handoff](2026-09-28-100510-other-strand-boundaries.md) preserves a new authored order lemma
for the Flores–Kimura–Rognerud incidence-algebra problem and the unresolved
graded-gentle boundary. Neither is a second conjecture resolution. Their
full targets remain open, without continuing allocation in this campaign.
Separate owner-directed campaigns are unaffected.

## Canonical implications

Add homological-implications Claim214 and the corresponding settled-target
index entry. The twenty-seventh full-resolution goal is achieved at
proved/agent level. Update the campaign, ledger and thread index together.
No manuscript was edited. Another campaign requires owner renewal.

Three new citation data files were produced:

- `data/homological-implications/soderberg-mapping-cone/citations.json`
- `data/homological-implications/soderberg-mapping-cone/journal-citations.json`
- `data/homological-implications/graded-gentle-closure/citations.json`

The [artifact manifest](../../../results/homological-implications/soderberg-mapping-cone/artifacts.json)
records their hashes and those of the frozen author files. Integrity checks
and structural catalog validation are not mathematical audits.
