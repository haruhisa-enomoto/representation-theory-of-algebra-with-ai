# Restricted Wakamatsu tilting and the novelty of the complement equivalence

Date: 2026-09-13T10:28:57+09:00
Agent: /root
Status: source audit and proved/agent synthesis of identified literature
Scope: finite modules over Artin algebras; the Cruz specialization below is checked for finite-dimensional algebras over each fixed field

## 1. Conclusion

The equivalence package in [the completion-transfer note](2026-09-13-101130-completable-wakamatsu-modules-and-complement-finiteness.md)
remains mathematically supported, but should not be counted as a certified
new implication missing from the literature. There is now a concrete
literature-based derivation, not merely the ambiguous Buan--Solberg remark:

- The projective-dimension-zero equivalence with universal ARC is a
  specialization of Cruz's published correspondence and its application
  to Wakamatsu tilting modules.
- Wei's derived invariance of Wakamatsu-silting complexes reduces the
  completable case to that projective case. This gives a short alternative
  derivation of the larger equivalence from existing results.
- Buan--Solberg already assert the general complement-finiteness connection
  informally. Their precisely stated fixed-algebra theorem is narrower:
  it concerns injective almost-complete cotilting modules.

This distinguishes three questions. The displayed equivalence is supported;
it is recoverable by a short combination of prior results; whether anyone
previously printed exactly the entire display as a theorem has not been
established. The last uncertainty is not grounds for claiming a new missing
implication. Novelty of the particular ordinary ARC witness over End_A(T)
is a separate question, not certified by this audit.

## 2. What the restrictions mean

Use finite RIGHT A-modules here. Write add(T) for direct summands of finite
direct sums of copies of T. A Wakamatsu tilting module T is self-orthogonal,
Ext_A^i(T,T)=0 for all i>0, and admits an exact sequence

    0 -> A -> T^0 -> T^1 -> T^2 -> ...

with all T^i in add(T), which remains exact under Hom_A(-,T).
WTC says that if pd_A(T) is finite, then T is a classical tilting module:
there is a FINITE add(T)-coresolution of A.

The restrictions concern T, not the global dimension of A or a dimension
over its endomorphism algebra:

- WTC at pd=0: every projective Wakamatsu tilting module T is a projective
  generator, equivalently A belongs to add(T).
- WTC at pd<=1: every Wakamatsu tilting module of projective dimension at
  most one is tilting.
- Completable WTC: every Wakamatsu tilting module T which belongs to
  add(U) for some classical tilting module U is already tilting.

The first statement does not assert merely that a projective module is
projective. Its conclusion excludes omission of projective summands of A.
A finite coresolution of A by projectives in add(T) splits backwards,
starting at its last nonzero term, and forces A into add(T). No such
backwards induction starts for an infinite coresolution. Conversely,
A in add(T) immediately gives the tilting generation condition.

The completable hypothesis includes finite projective dimension, because
T is a summand of a finite sum of copies of U. It does not say that every
self-orthogonal finite-projective-dimension module admits a completion.
Bongartz completion supplies that implication at pd<=1, not in general.

All equivalences here have universal algebra quantifiers. For example,
ARC over all finite-dimensional k-algebras implies completable WTC over
all such algebras. The proofs change the algebra. No equivalence of these
properties for one fixed algebra is being asserted.

## 3. The projective case is contained in Cruz's correspondence

Tiago Cruz, *Higher Morita--Tachikawa correspondence*, Bulletin of the
London Mathematical Society 56 (2024), 2647--2660,
DOI 10.1112/blms.13090, published version, Section 4, pp. 2657--2659;
Theorem 3.3 on p. 2655 supplies the correspondence.

An n-quasi-generator, in his terminology, has a finite proper
add(M)-coresolution of the regular module of minimal length n. At n=0
this just means generator. His Conjecture 4.2 asks that a self-orthogonal
n-quasi-generator have projective dimension at most n; its n=0 case
is explicitly identified with ARC.

In Proposition 4.4 the self-orthogonal n-quasi-generator M becomes a
Wakamatsu tilting module of projective dimension exactly n over its
endomorphism algebra. At n=0 only the PROJECTIVE case of WTC is used to
deduce ARC. Conversely, apply Theorem 3.3 to a projective Wakamatsu
tilting module. On the endomorphism side it is a generator, and
Proposition 4.5 makes it self-orthogonal there. ARC makes it projective
there as well; the inverse correspondence makes it a projective generator
on the original side. This is the n=0 specialization of the reasoning in
Corollary 4.6, not a claim that the restricted equivalence is the verbatim
statement of Corollary 4.6.

Thus, universally over finite-dimensional algebras over each fixed field,

    ARC <=> WTC at pd=0.

Opposite algebras in the correspondence are essential and remain within
this scope. The original arXiv:2304.01370v1 is not interchangeable with the
published version: the published reverse implication and Proposition 4.5
are used here. They were read in the publisher HTML and the existing local
published derivative, lines 645--710; PDF pp. 12--13 were visually checked.
The ordinary proof already recorded in the completion-transfer note is
consistent with this specialization, not evidence of its novelty.

## 4. Wei reduces completable WTC to the projective case

Jiaqun Wei, *Wakamatsu-silting complexes*, arXiv:1307.0203v1 (2013),
later published in Communications in Algebra 46 (2018), 2417--2427,
DOI 10.1080/00927872.2017.1383996. The exact version checked for the
following statements is the arXiv TeX, `source/arxiv-source.tex`:

- Lines 950--964, corollary labelled `wstde`: derived equivalences
  preserve and reflect Wakamatsu-silting complexes.
- Lines 1052--1068, proposition labelled `wstm`: a module concentrated
  in degree zero is Wakamatsu-silting precisely when it is a Wakamatsu
  tilting module.
- Lines 374--425 and 885--903 give the core categories and definition.

These statements concern finite modules and bounded derived categories
of Artin algebras. Their proofs and the bounded-core condition were read.
No assertion about arbitrary derived images being modules is needed.

Here is the full application. Let U be a classical tilting right A-module
and T a Wakamatsu tilting module in add(U). Put B=End_A(U), with ordinary
composition. The tilting equivalence is

    F=RHom_A(U,-): D^b(mod-A) -> D^b(mod-B).

It takes U to B and T to the ordinary projective right B-module

    P=Hom_A(U,T).

Indeed T is in add(U), so its higher Ext from U vanishes, and Hom_A(U,-)
identifies add(U) with proj-B. Wei's two results imply that P is
Wakamatsu tilting. If the projective case of WTC holds over B, then
B belongs to add(P). Apply the inverse equivalence to conclude
U belongs to add(T). Hence add(T)=add(U), and T is tilting.

This proves

    universal WTC at pd=0 => universal completable WTC.

The reverse is immediate: every projective T admits the tilting completion
A direct_sum T. Together with Cruz and Bongartz completion this recovers

    ARC <=> WTC at pd=0 <=> WTC at pd<=1 <=> completable WTC

at fixed-field universal scope. The same reduction between the WTC
restrictions works for Artin algebras. The earlier ordinary proof gives
the Artin-algebra ARC identification without extending Cruz's stated
field-specific application by citation alone.

Finally Mantese--Reiten, *Wakamatsu tilting modules*, Journal of Algebra
278 (2004), 532--552, Theorem 4.5, p. 547, identifies infinitely many
complements of an almost-complete tilting module with its Wakamatsu
tilting property. Such a module has a tilting completion by hypothesis.
Thus the displayed equivalent statements imply tilting-complement
finiteness. Its reverse implication to universal ARC is classical.
The entire equivalence package is consequently a short synthesis of
existing ingredients. Attaching the other members of C still uses claim
27 and is not attributed to these tilting papers.

## 5. What Buan--Solberg actually supplies

Aslak Bakke Buan and Oyvind Solberg, *Relative cotilting theory and almost
complete cotilting modules*, Algebras and Modules II, CMS Conference
Proceedings 24 (1998), 77--92. The checked artifact is the 16-page author
version at https://oyvinso.folk.ntnu.no/Papers/almostcompnakayama.pdf.
It is not a page-by-page comparison with the printed proceedings.

Theorem 3.4, local p. 6, is precise: for a fixed Artin algebra Lambda,
GNC(Lambda) is equivalent to finite complement counts for its INJECTIVE
almost-complete cotilting modules. The introduction makes this same
restriction explicit. It does not directly state the unrestricted
same-algebra complement equivalence.

In Section 6, local p. 14, they instead begin with an arbitrary
almost-complete cotilting module M and the chains of perpendicular
categories associated with its complements. They then write:

> The Generalized Nakayama Conjecture states that these sequences always are finite.

This sentence is at line 865 of
`references/derived/text/buan-solberg-relative-cotilting-1998.txt`;
its context is lines 857--875. Both this page and Theorem 3.4 were
visually checked. The sentence is real prior assertion of the broader
connection, but does not explain the missing change-of-algebra argument.
Proposition 5.7 supplies the opposite direction, from an ARC-type
counterexample to infinitely many complements. Neither result licenses
quietly removing the injectivity restriction in Theorem 3.4.

Mantese--Reiten's later discussion on p. 547 explicitly records only
completable WTC => complement finiteness => GNC. Unger's Handbook chapter
also isolates the projective restricted complement theorem. I did not
obtain the original Happel--Unger 1998 article in this audit, and cannot
certify that it omits the general universal reverse. The precise
1998 attribution remains incomplete. Section 4 avoids depending on its
resolution for the present novelty assessment.

## 6. Discovery coverage and limits

The local catalog was consulted first. Targeted public queries covered
projective Wakamatsu modules, projective dimension zero and one,
completable/partial tilting modules, and the GNC/complement equivalence.
The relevant Buan--Solberg, Mantese--Reiten, Cruz, and Wei passages were
read directly. Mantese--Reiten Section 5 contains complement constructions,
not the reverse ARC implication. Later and current leads were screened;
this was not a full proof audit of every citing paper.

The following checks deliberately used OpenAlex only:

    uv run python tools/reference_citations.py doi:10.1016/j.jalgebra.2004.03.023 --provider openalex
    uv run python tools/reference_citations.py doi:10.1080/00927872.2017.1383996 --provider openalex
    uv run python tools/reference_citations.py doi:10.1112/blms.13090 --provider openalex

They completed that provider's pagination: respectively 64 records
(63 deduplicated leads), one record, and one record. The last was the
2025 Divaani-Aazar--Fallah--Tousi WTC paper, already checked for its
GARC=>WTC implication. These counts are discovery coverage, not an
assertion that the provider indexes all scholarly citations.

Exact-title citation lookup for Buan--Solberg failed to resolve in
OpenAlex, and Semantic Scholar returned HTTP 429. Happel--Unger's
exact-title lookup also failed to resolve in OpenAlex. Those failures
do not mean either paper is uncited.

An initial Cruz DOI query was contaminated by an incorrect local catalog
association: the DOI had been extracted from the reference list of
arXiv:2407.06353v2. That result is discarded. The DOI was removed from
that item's identity with a manual provenance guard, and the published
Cruz item's author, year and DOI were corrected against the publisher.
After selected metadata refreshes the query resolved Cruz correctly and
returned the one record stated above. Source originals were not edited.

The search also identified and fetched Chang--Tang's
arXiv:2608.20722v2, on full-rank self-orthogonal modules without tilting
completion. Its related conjectures are distinct from WTC; no resolution
from that paper is being certified by this audit or added to claim 173.

## Canonical implications

Claim 173 retains its exact mathematical statement and proved/agent
status, with this note added as literature-derived supporting evidence.
The ledger replaces the general novelty caveat by the explicit finding:
the projective equivalence is contained in Cruz, and the completable
equivalence follows from Wei plus that specialization. Do not count this
package as a certified new missing implication. No statement here settles
C, unrestricted WTC or FDC, or independently audits the original transfer.
No computations or data outputs were produced.
