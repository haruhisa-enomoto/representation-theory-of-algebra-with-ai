# Existing literature closure of Enomoto's factorial-Schubert conjecture

Date: 2026-09-06T18:30:02+09:00
Agent: codex

## Corrected status

Enomoto, *Bruhat inversions in Weyl groups and torsion-free classes over
preprojective algebras*, arXiv:2002.09205v2, Conjecture A.8, asks whether
the Schubert variety X_w in G/B is factorial exactly when
|supp(w)|=|Binv(w)|. The source is `arxiv-source.tex`, lines 2199–2207;
G is a simple complex algebraic group and W its Weyl group.

This conjecture already has a literature closure. Changzheng Li,
Konstanze Rietsch, and Mingzhi Yang, *An anticanonical perspective on G/P
Schubert varieties*, [arXiv:2506.18388v1](https://arxiv.org/abs/2506.18388v1),
prove it in simply-laced type and refute the unrestricted assertion in
non-simply-laced type. This is a selection correction, not a resolution
produced by the union campaign.

## Exact source match

Local source:
`references/items/arxiv/2506.18388v1/source/Picard_arxiv.tex`.

- `p:Qcal`, lines 794–803, identifies Q-factoriality with the equality of
  the number of relevant coroots and the rank of the relevant lattice,
  and factoriality with the integral basis condition.
- `t:Factorialsl`, lines 808–818, proves that in simply-laced type the
  cardinality condition suffices for factoriality, even for G/P.
- `r:Emoto`, lines 820–824, explicitly identifies Enomoto's Conjecture A.8,
  its simply-laced proof, and the failure outside simply-laced type. For
  G/B, the two cardinalities are those in the original conjecture.
- `r:G2`, lines 828–838, lists Q-factorial nonfactorial examples,
  including X_(s_2 s_1 s_2) in G_2/B. Thus the original full assertion is
  refuted in literature, while its simply-laced restriction is
  proved/literature.

The versioned source was fetched using `tools/fetch_arxiv.py` after the
local catalog check. The source originals remain in the ignored reference
workspace. No new representation-theoretic assertion is inferred from the
neighboring conjectures.

## Canonical implications

Add this existing closure to the brick source/status guide and the
settled-conjecture selection index. Do not allocate A.8 as an open target
or increment the union resolution count. The owner's subsequent exclusion
of specific preprojective-brick targets is retained; this record only
corrects the source map.
