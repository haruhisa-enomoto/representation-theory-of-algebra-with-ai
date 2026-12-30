# Source and later-literature coverage

Checked: 2026-09-28 JST by /root. This is source/status work, not an
independent audit of the constructing proof.

The selected target is Christoffer Söderberg, *Preprojective algebras of
d-representation finite species with relations*,
[arXiv:2109.15187v3](https://arxiv.org/abs/2109.15187v3),
`Preprojective_Algebras_of_d-Representation_Finite_Species_with_Relations.tex`
2269–2271. It asks to remove acyclicity from the mapping-cone theorem
2243–2245. The standing field is perfect from line 1942 onward.
The exact target was already in the seventeenth-campaign local conjecture
inventory, lines 148–149; `existing-target-record.json` freezes that occurrence.
No matching internal closure or separate allocation was found.

The paper appeared in Journal of Pure and Applied Algebra 228(4) (2024),
107520, DOI [10.1016/j.jpaa.2023.107520](https://doi.org/10.1016/j.jpaa.2023.107520).
The arXiv landing page still identifies v3, October 18, 2022, as latest.
The journal-final full text returned HTTP403 and was not compared. The exact
resolved formulation is therefore pinned to arXiv v3, not silently equated
with uninspected journal wording.

Both the arXiv and journal-DOI forward-citation queries completed with
Semantic Scholar and OpenAlex. Each returned the same four merged records.
Semantic Scholar resolved the correct author/title with the journal DOI;
OpenAlex resolved the arXiv manifestation W4286950159. Thus the DOI query
does not establish coverage of a separate OpenAlex journal manifestation.
Provider-complete pagination is not complete coverage of the literature.

The citing papers were screened in versioned TeX:

- Söderberg, *Jacobian Algebras of Species with Potentials and
  2-Representation Finite Algebras*, arXiv:2510.04865v1. Its introduction
  111–224 and discussion 1278–1280, 1453–1457 concern cuts and 2-APR
  tilting; no general removal of the mapping-cone acyclicity hypothesis was
  located. It still describes general acyclicity as conjectural.
- Hubery, *On the global dimension and Koszul property for preprojective
  algebras*, arXiv:2509.21448v1, `preproj-gl-dim-Koszul.tex`, introduction
  through 103. The relevant results concern ordinary hereditary/Dynkin
  preprojective algebras, not the unrestricted higher mapping-cone claim.
- Xing, *Replicated algebras derived equivalent to higher Auslander
  algebras of type A*, arXiv:2511.22655v1. The abstract, introduction and
  Söderberg citation contexts concern replicated algebras and higher
  Auslander algebras; no resolution of this mapping-cone statement was found.
- Fujita–Murakami, *Deformed Cartan matrices and generalized preprojective
  algebras II: General type*, arXiv:2302.14315v2. The abstract, introduction
  and citation context concern deformed Cartan matrices and generalized
  preprojective algebras, not this unrestricted higher mapping-cone claim.

The author's 2026 thesis, *Higher Auslander-Reiten Theory for Species with
Relations*, Uppsala Dissertations in Mathematics 146, ISBN978-91-506-3156-2,
[official repository PDF](https://diva-portal.org/smash/get/diva2%3A2015801/FULLTEXT01.pdf),
still states the mapping-cone theorem with acyclicity in Theorem3.1.2,
printed/PDF page27. That page was prepared with the repository utilities and
visually inspected. Local original:
`references/items/papers/soderberg-2026-thesis/original/thesis.pdf`;
derivative `references/derived/text/soderberg-2026-thesis.txt`, 1132–1143.
The downloaded thesis overview has 46 PDF pages; the individual reprinted
journal paper was not part of this file. The thesis provides current context,
not proof that no unpublished resolution exists.

Targeted title/author searches for the mapping-cone and acyclicity conjecture
located no matching later general resolution. The supported conclusion is
only that none was found within this recorded coverage; publication priority
is not certified.

Supporting primary sources fetched this session are Grant–Iyama,
arXiv:1902.07878v3, *Higher preprojective algebras, Koszul algebras, and
superpotentials*, Compositio Math.156 (2020), 2588–2627,
DOI10.1112/S0010437X20007538, and Pasquali, arXiv:1505.04980v2,
*Tensor products of higher almost split sequences*, JPAA221 (2017),
645–665, DOI10.1016/j.jpaa.2016.07.010. Pasquali belongs to the initial
route; the final argument uses Grant–Iyama directly. Exact mathematical
dependency locators belong to the authored proof.

Citation data produced in this campaign:

- `data/homological-implications/soderberg-mapping-cone/citations.json`
- `data/homological-implications/soderberg-mapping-cone/journal-citations.json`
- `data/homological-implications/graded-gentle-closure/citations.json`

The last file belongs to the unresolved alternative strand. It returned ten
merged citing records, with both providers completing pagination. In
particular Barmeier–Wang arXiv:2602.17370v1 still states the relevant graded
gentle/skew-gentle assertions at TeX2484 and 2505–2510. No new target was
discovered or allocated from these forward searches.
