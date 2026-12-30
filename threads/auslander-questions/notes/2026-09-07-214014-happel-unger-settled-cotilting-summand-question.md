# The cotilting-summand question was already refuted

Date: 2026-09-07T21:40:14+09:00
Agent: codex

Status: refuted, with checked literature evidence. This is a catalog
correction, not a new campaign resolution.

## Exact source match

AUS-027 comes from Auslander–Reiten, *Applications of contravariantly finite
subcategories*, Advances in Mathematics 86 (1991), 111–152,
[DOI](https://doi.org/10.1016/0001-8708(91)90037-8), printed p. 145,
PDF p. 35. After Proposition 5.12 they ask whether the left all-positive-
Ext perpendicular of a summand of a general cotilting module must be
contravariantly finite. The prepared text is
`references/derived/text/auslander-reiten-applications-contravariantly-finite-1991.txt`,
lines 3409–3415.

Dieter Happel and Luise Unger, *Partial tilting modules and covariantly
finite subcategories*, Communications in Algebra 22 (1994), 1723–1727,
[DOI](https://doi.org/10.1080/00927879408824931), explicitly identify the
dual question in their introduction, p. 1723, and give a negative answer
in Section 1, p. 1724. This is the exact question, including existence of
a tilting completion, rather than an example of an uncompletable
self-orthogonal module.

Their field is algebraically closed. Let H be the Kronecker algebra, R a
simple regular H-module, and Lambda=H[R] its one-point extension.
This algebra has dimension seven and global dimension two. The new simple
injective I has projective dimension two. It is a direct summand of the
tilting module D(Lambda). Nevertheless I-perp, the category defined by
Ext_Lambda^j(I,X)=0 for every j>0, is not covariantly finite. The source
shows that it contains all the unaffected homogeneous tubes and no
preprojective indecomposables; preprojective modules have no left
I-perp approximation.

To translate exactly to AUS-027, put A=Lambda^op and apply ordinary field
duality. The regular left A-module A=D(D(Lambda)) is a finite-injective-
dimension cotilting module, and T=D(I) is its simple projective summand.
The identities

    Ext_A^j(DX,DI) = Ext_Lambda^j(I,X)

identify the left perpendicular of T with D(I-perp). A right approximation
there would dualize to a left I-perp approximation. Hence this left
perpendicular is not contravariantly finite. Thus the answer is negative
even for a simple projective summand of the regular cotilting module of an
algebra of global dimension two. General infinite-dimensional homological
conditions are not needed for the failure.

## Availability and audit

The local catalog had no item under the published title. Targeted lookup
in the Benson Happel–Unger directory found

    maths-papers/ha/happel-unger/partial-tilting-modules-and-contravariantly-finite-subcategories.pdf

The filename says contravariantly; the paper's printed title says
covariantly. The repository preparation tool extracted all five pages to
`references/derived/text/happel-unger-partial-tilting-covariantly-finite-1994.txt`.
PDF pp. 1–2 were rendered, and the full counterexample on p. 2 was checked
against its image. The publisher's page confirms the title, authors,
1994 volume, pages, and DOI; 2007 is its online posting date, not the
paper's publication year. The catalog metadata was refreshed.

The existing same-day forward-citation report for the 1991 source already
contains this paper among its 669 merged results. OpenAlex completed 689
raw records; Semantic Scholar failed with HTTP 429. The earlier dossier
had not checked this relevant title. The present correction uses the actual
paper, not a citation-provider abstract or a search summary.

## Canonical implications

Mark AUS-027 resolved negatively by literature and remove it from the live
candidate crosswalk. AUS-028, concerning finite Ext-injectives when the
perpendicular is contravariantly finite, is not answered by this example.
No new claim coordinate is needed for this historical status correction.
No allocation or resolution is added to the campaign totals.
