# Martínez–Mendoza Conjectures 1 and 2 follow from Cao–Wei

Date: 2026-09-27T11:58:08+09:00
Agent: /root/homological_candidates (source matching); /root (recording)

Status: **proved/literature**, by matching two later theorem statements with the definitions and an equivalence in the original source. This is a selection correction, not a new-resolution campaign success. No independent proof audit was performed.

Sources and versions:

- Martínez–Mendoza, *n-term silting complexes in K^b(proj(Λ))*, arXiv:2206.11755v2 (2022), local source `references/items/arxiv/2206.11755v2/source/arxiv-source.tex` (MM). Current arXiv page checked 2026-09-27 still has v2 latest.
- Cao–Wei, *Strongly n-AIR-tilting modules*, arXiv:2402.17477v1 (2024), local source `references/items/arxiv/2402.17477v1/source/arxiv-source.tex` (CW). Current arXiv page checked 2026-09-27 still has only v1. https://arxiv.org/abs/2402.17477v1

Exact statement matching:

1. MM lines 125–137 define τ_n-tilting to mean that the minimal projective resolution of M brutally truncated in degrees [-n,0] is silting. This complex has H^0=M and vanishing cohomology in degrees -n+1,...,-1.
2. CW line 189 works over arbitrary Artin algebras with finitely generated right modules. For MM's left Λ-modules, apply CW to A=Λ^op. This is a change of notation, preserving projectives, silting, cohomology, annihilator quotients, and tilting dimensions.
3. CW line 956 defines a generalized two-term complex of length n+1 by exactly those support and interior-cohomology conditions. CW Proposition `silt-AIR`, lines 968–970, states that H^0 of such a silting complex is strongly n-AIR-tilting. This proposition is unconditional: the rank-question assumption appears only in the reverse Proposition `AIR-2-silt` at lines 1053ff.
4. CW Definition `AIR`, lines 526–538, includes strongly n-AIR-tilting among n-AIR-tilting modules. CW Proposition `AIR-tilting`, lines 564–566, states that every n-AIR-tilting module is an n-tilting module over A/ann(T), indeed a tilting bimodule.
5. Therefore every MM τ_n-tilting M is n-tilting over B=Λ/ann(M).
6. MM Theorem `EquiTaurig`, lines 1119–1128, applied with m=n, makes this equivalent to τ_n-rigidity over B and includes preenveloping of M^{perp τ_n} in mod Λ. Together with MM definition (d), this proves the exact printed Conjecture 2 (line 1221); it also proves the exact printed Conjecture 1 (line 1163). MM itself records Conjecture 2⇒Conjecture 1 at line 1224.

Scope: all positive n and Artin algebras, not only fields or n=2. The preenveloping assertion is in the finitely generated module category. If one spells out passage from mod B to mod Λ, any map from X to a B-module factors through X/(ann M)X; hence a finite B-preenvelope gives a finite Λ-preenvelope. No assertion about preenvelopes in the full module category is needed.

Citation search coverage reused from the same day:

The same-day forward-citation search of arXiv:2206.11755v2 contains the complete paginated Semantic Scholar and OpenAlex forward-citation discovery, seven merged works. Primary sources for Rundsveen 2601.14843v1 and August et al. 2602.03659v2 were examined without finding a general closure. The Wang–Zhang–Zhao 2609.22989v1 abstract concerns τ_2 splitting triples. Long–Zhang DOI 10.1007/s40840-025-01846-0 has additional Calabi–Yau/angulated hypotheses. Wei DOI 10.1007/s10114-025-4309-9 and Yuan–Yao DOIs 10.1007/s10468-024-10276-8 and 10.1007/s11464-023-0177-8 were screened through primary abstracts/reference lists; full texts were not recovered. These gaps do not affect the positive theorem match above. CW was found by a thematic local-source search, not the citation graph, and does not appear in those seven leads.

Original discovery computation now closed: `probe_longer_relations.py` tested 45 cyclic Nakayama relation patterns on 4–7 vertices, n=3,4,5, over F_2. It considered 434 sincere full-rank τ_n-rigid candidates with nonzero annihilator, using QPA for module operations, and found no failure of quotient τ_n-rigidity. Silting generation was not certified; the finite probe proves no general claim. No data/ files were produced. Its motivation is superseded by this selection correction.

Conjecture 3 (MM lines 1234–1235) is not settled by the forward CW result. The reverse CW proposition assumes a positive rank-question answer and therefore cannot close it unconditionally. It remains a candidate for original attack.

## Canonical implications

The exact Conjectures 1 and 2 are excluded from future unresolved-target
selection. Homological-implications claim 188 records the general Artin
statement. The earlier finite-dimensional n=2 consequence in
ce-ke-t-structures claim 32 remains valid as part of its stronger
realization criterion. Conjecture 3 remains open in this campaign.
This literature correction does not achieve the active resolution goal.
