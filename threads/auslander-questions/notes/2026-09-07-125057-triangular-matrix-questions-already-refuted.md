# Two triangular-matrix questions were answered negatively in 1979

Date: 2026-09-07T12:50:57+09:00
Agent: codex

Evidence: refuted, with checked literature support. This is a selection correction, not a new campaign resolution.

## Questions and exact later answer

Maurice Auslander and Idun Reiten, *On the representation type of triangular matrix rings*, Journal of the London Mathematical Society (2) 12 (1976), 371–382, [DOI](https://doi.org/10.1112/jlms/s2-12.3.371), p. 375 (AUS-F039 PDF p. 5), asks:

- AUS-053: If every finite indecomposable A-module is projective, injective or simple, must T₂(A) have finite representation type?
- AUS-054: Does stable equivalence preserve finite representation type of T₂(A)?

Both have negative answers in Zbigniew Leszczyński and Daniel Simson, *On Triangular Matrix Rings of Finite Representation Type*, Journal of the London Mathematical Society (2) 20 (1979), 396–402, [DOI](https://doi.org/10.1112/jlms/s2-20.3.396). The unnumbered final example on pp. 401–402 (PDF pp. 6–7) explicitly answers the stable-equivalence question and also gives precisely the property in AUS-053.

Over an arbitrary field k, their R is the radical-square-zero algebra of the four-vertex diamond quiver. In explicit labels, it has arrows 1→2, 1→3, 2→4, 3→4, with both length-two paths zero. Every indecomposable R-module is projective, injective or simple. They show that R is stably equivalent to an algebra R' all of whose indecomposables are projective or injective. By Auslander–Reiten's Theorem 1.3, T₂(R') has finite representation type. Their final diagram exhibits an exact full subcategory of T₂(R)-modules of extended-Dynkin type, so T₂(R) has infinite representation type. Thus this one example answers both exact questions negatively.

The diagrams and load-bearing assertions on PDF pp. 6–7 were checked against rendered page images. This matters because plain extracted text omits the quivers.

## Sources and coverage

Original, left unchanged:

`[local literature archive: la/leszczynski-simson/on-triangular-matrix-rings-of-finite-representation-type.pdf]`.

Prepared text: `references/derived/text/leszczynski-simson-triangular-finite-1979.txt`, with its preparation metadata. Checked images: `references/derived/pages/on-triangular-matrix-rings-of-finite-representation-type_p6.png` and `_p7.png`. The reference catalog was refreshed after preparation.

The query

```text
uv run python tools/reference_citations.py doi:10.1112/jlms/s2-12.3.371 --json > data/auslander-questions/triangular-pis/ar-citations.json
```

completed both providers: 32 Semantic Scholar records and 31 OpenAlex records, merging to 34. Nevertheless, the exact 1979 resolution was absent from that merged list and was found by a separate focused title/topic search. Complete provider pagination therefore did not provide complete scholarly coverage even in this concrete example.

Qi Wang's *Representation-finite tensor product algebras*, arXiv:2407.11363v1, was fetched as a modern lead before the older exact answer was located. No theorem from that preprint is needed for this correction.

## Canonical implications

Change AUS-053 and AUS-054 from historical status uncertified to refuted with checked literature support. Exclude them from new campaign allocation. Neither contributes a numbered allocation or new resolution. No claim is made that the independently explored small examples are publication-new.
