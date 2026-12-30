# Type-A solid lattices: review scope and bounded prior-art comparison

Date: 2026-10-03T11:41:00.979586+09:00
Agent: Codex (GPT-6)
Status: Claim 38 remains proved/agent, with a bounded independent no-gap
check reported by dot. Not owner-checked, formally verified, or novelty-certified.
This note records the review and a bounded literature comparison; no
generalization or computation was undertaken.

## 1. Present answer and exact reviewed scope

Over any field, for M over the equioriented quiver 1->...->n,

    Sol(M) is a lattice
       iff the interval summand support S is intersection-closed
       iff add(M) is closed under images of maps between its objects
       iff add(M)=Fac(M) intersect Sub(M).

Equivalently all nested solid U<=V satisfy Hom(U,M/V)=0. Multiplicities
do not matter. Independently of any closure hypothesis, in this type-A setting,

    Fac(M) intersect Sub(M)
      = add{I intersect J : I,J in S, intersection nonempty}.

The right side is the unique least summand-support enlargement producing a
solid lattice. Minimality is at the support/additive-category level, not at
the level of particular copies or embeddings.

The reported independent review
covers the complete equivalence, intrinsic operations and minimal repair,
including arbitrary fields, positive multiplicities, the exceptional
interval Z=H in the radical comparison, and necessity against arbitrary
other summands. It checks actual-submodule issues: full invariance yields
projection decomposition, inter-copy maps yield equal tails, and a solid
submodule restricts to a solid on a direct summand. The converse restriction
claim is NOT used or asserted. Boundary cases in sufficiency were checked.

Full proofs:
- [Original proof and repair examples](2026-10-03-111939-equioriented-type-a-solid-lattices-image-closure-and-repair.md).
- Self-contained review packet.

This is a stronger answer to the original question because it explains
both why a pair fails and exactly what must be added. The obstruction is
a missing image, rather than the mere occurrence of a crossing pair.

## 2. Bounded search and source selection

Search target: the exact equivalence between intrinsic Sol(M) lattice
existence and image-closed add(M), for an arbitrary equioriented type-A
module, together with the least summand repair by interval intersections.

The local catalog was checked first for image/ICE/IE-closed subcategories,
torsion-simple objects, torsion shadows and interval results. Relevant
source passages were then read, not inferred from titles. Current arXiv
versions were checked for 2010.05433 (v2), 2201.00595 (v1),
2208.13937 (v1), 2603.13006 (v3), and 1808.10346 (v1).

A new forward-citation query on Enomoto 2005.05536 returned 33 merged
records: Semantic Scholar retrieved 32/32 and OpenAlex 13/13, with successful
provider pagination. The closest classification leads were inspected below.
The earlier Thomas query returned 24 merged records (21/21 and 13/13).
Provider completeness is not exhaustive literature coverage.

General web phrase queries were noisy and did not produce a useful exact
candidate. ArXiv phrase searches for image closure and torsion parts were
also imprecise; interval-completion results were mainly unrelated graph
completion. Those negative search results are not used as evidence of
novelty. The categorical interval and twin-rigid completion comparisons
below are the substantive checks.

No exact predecessor for the full iff or its least-repair interpretation
was located within this bounded source set. This is NOT a claim that
none exists.

## 3. Known image/IE/ICE results and the precise difference

### Image closure is established vocabulary

Enomoto, Rigid modules and ICE-closed subcategories in quiver
representations, [2005.05536v3](https://arxiv.org/abs/2005.05536v3),
Lemma 3.2; local source
references/items/arxiv/2005.05536v3/source/arxiv-source.tex, 469--496.
Hypotheses: hereditary artin algebra and a RIGID module P.
Conclusion: Fac(P) intersect Sub(P)=add(P), described as image closure.
It is not an arbitrary-M solid-lattice theorem.

The equivalence between image-closed add(M) and Fac(M) intersect Sub(M)
equals add(M) is itself elementary: factor a module in the intersection as
the image of M^r ->> Z -> M^s. No novelty is proposed for this equivalence.

Enomoto--Sakai, [2208.13937v1](https://arxiv.org/abs/2208.13937v1),
source/arxiv-source.tex 312 and bibliography 2094--2096, points back to
Auslander--Smalo, Preprojective modules over artin algebras, J. Algebra
66 (1980), 61--122, for historical image-closed subcategories.
An existing local text derivative was screened at 4948--4952, 5023--5029,
5119--5125, and 5333--5341: it leads to preprojective/preinjective
partition and approximation results. That historical source was not
fully read or visually verified here, and no theorem from it is used
as load-bearing evidence or as a proof of absence.

### IE and ICE impose additional closure

Enomoto--Sakai, [2010.05433v2](https://arxiv.org/abs/2010.05433v2),
source/arxiv-source.tex 395--442, works in an abelian length category.
ICE means images, cokernels AND extensions. The complete lattice there
is the poset of such SUBCATEGORIES.

Enomoto--Sakai, [2208.13937v1](https://arxiv.org/abs/2208.13937v1),
source/arxiv-source.tex 442--453, characterizes IE-closed subcategories
as intersections of a torsion class and a torsion-free class.
Its twin-rigid classification (349--360, 629--639) assumes hereditary
artin algebras. Its completion theorem (744--757) assumes P rigid and
I rigid in cok(P), and completes (P,I) to a twin rigid pair.
These are different from arbitrary-M image closure and the least
support repair in Claim 38.

The more recent Gao--Liu--Liu,
[A characterization of IE-closed subcategories via tau-tilting theory,
2603.13006v3](https://arxiv.org/abs/2603.13006v3),
source/20260831IE-closed_cubcat_and_ext-pair.tex 238--245 and 306--312,
uses image AND extension closure and left-and-right finite IE classes.
Its parametrization by canonical twin support tau-tilting modules does
not remove that extension requirement.

A concrete distinction already lies in the repaired A3 example.
Let C=add(I[1,2] direct-sum I[2,3] direct-sum S_2). It is image-closed.
It is not cokernel-closed: the map I[2,3]->I[1,2] with image S_2 has
cokernel S_1 outside C. It is not extension-closed: the nonsplit extension

    0 -> I[2,3] -> I[1,3] direct-sum S_2 -> I[1,2] -> 0

has endpoints in C and middle term outside C. This is Thomas's interval
extension rule; it is not a new classification result. Thus neither IE
nor ICE is necessary for the solid lattice in Claim 38, and merely
replacing our phrase by IE/ICE would change the assertion.

Enomoto, [2201.00595v1](https://arxiv.org/abs/2201.00595v1),
source/arxiv-source.tex 775--824, treats torsion hearts and the lattices
of wide and ICE-closed subcategories. These are again posets of
subcategories, not actual cuts in one module.

## 4. Torsion shadows do not identify the fixed-module poset

Garver--McConville--Mousavand,
[A categorification of biclosed sets of strings,
1808.10346v1](https://arxiv.org/abs/1808.10346v1),
source/main.tex 858--890, defines shadows T intersect C for fixed C.
Their lattice existence by intersection closure concerns these
subcategories. The earlier source caveat about unrestricted join
preservation remains; Claim 38 uses none of that assertion.

Even for M=I[1,2] over A2, the two observations differ. All three
tails 0<S_2<M are solid by the interval Hom rule, whereas the only
shadows on add(M) are 0 and add(M). In particular T=0 and
T=add(S_2) have the same zero shadow but different parts 0 and S_2.
Thus a shadow-lattice theorem alone cannot supply the needed
identification, even when add(M) is image-closed.

This comparison is an elementary explanatory application of the
reviewed interval facts, not a new general theorem.

## 5. Interval structure, completions, and what may be additional

Thomas, [1110.3040v1](https://arxiv.org/abs/1110.3040v1),
Propositions 5.1, 6.1, 6.2 and Lemma 8.2 (number locators supplied
by the reviewer), local source/tamari-arxiv.tex 267--276, 333--353,
477--502, supplies interval decomposition, Hom, extensions and
component detection of epimorphisms, over every field (87--90).
Its torsion-class/Tamari theorem at 547--586 is ambient.

Krause--Stoye,
[2601.22649v2](https://arxiv.org/abs/2601.22649v2),
source/intervals.tex 419--471, 493--541, 592--625 and 664--680, studies additive
interval subcategories under quotients, subobjects, kernels,
cokernels and extensions. Its closure-class lattices and
combinatorial descriptions are relevant background, not the fixed-M
solid-lattice characterization.

Intersection closure for intervals and its one-step generation by
pairwise intersections are elementary. The categorical identity

    Fac(M) intersect Sub(M)=add{nonempty intersections from S}

is likewise an elementary consequence of the known interval facts.
We do not present either as a new independent theory or certified
new theorem. Once Claim 38's iff is established, least repair is a
short closure corollary. The potentially additional statement is the
connection to ACTUAL solid-lattice existence, especially necessity
proved by the missing-image obstruction that survives every other
summand.

Pavon, [2312.04384v1](https://arxiv.org/abs/2312.04384v1),
Lemma 2.2 and Proposition 2.8, source/torsion-simple.tex 453--462
and 562--579, supplies the Hom characterization and full invariance.
Enomoto [2609.10217v2](https://arxiv.org/abs/2609.10217v2),
source/main.tex 340--395 and 463--499, supplies the actual-part
formulation and finiteness. The present criterion was not found in
these checked portions or targeted source searches.

## 6. Assessment and stop point

The useful retained answer is exact and independently checked within
its stated type-A scope. Sufficiency has a short elementary proof from
standard interval and torsion facts; it is not attributed to an
unlocated published theorem. Necessity and the no-substitute repair
mechanism are the substantive explanatory steps in the project's proof.

The bounded literature comparison has not located an exact predecessor,
but historical image-closure literature and alternative terminology
remain limitations. Do not call the result novel, a new theory, or a
formal proof. No mathematical blocker remains within the reported
review scope; novelty remains unresolved. Stop here before any further
generalization or manuscript work.

## Canonical implications

Retain Claim 38 as proved/agent with the exact reported bounded independent
check. Make the unconditional Fac/Sub identity and support-level
minimality explicit. Link both full proofs and this literature boundary
from the concise overview. Preserve all other claims and stopped topics.
