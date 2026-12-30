# Hanihara's revision and its effect on the reflexive-equivalence manuscript

Date: 2026-10-18T21:55:02+09:00
Agent: Codex /root
Status: literature comparison; no mathematical claim changes status

## Conclusion and scope

The changes from Hanihara's arXiv v1 to v2 require no mathematical repair
to the current manuscript *Reflexive equivalence and reflexive-minimal
algebras*. They do not supply its least-algebra theorem or remove the
hypotheses distinguishing Hanihara's Morita theorem from that theorem.
The manuscript already cites v2.

There is a bibliographic update: Hanihara's paper was published on
1 October 2026 in *International Mathematics Research Notices* 2026,
no. 19, rnag218, DOI 10.1093/imrn/rnag218. The manuscript still calls it
a preprint. Published theorem numbering remains unchecked because the
journal full text was inaccessible in this session.

This is a completed comparison of the arXiv revision and its consequences
for the manuscript, with an access-blocked comparison against the journal
text. It is not a new general priority search or an independent proof audit.
The starting knowledge assumed here is the manuscript's definition of
reflexive equivalence using the regular-module dual, and its construction
of the basic least algebra A_min.

The inspected manuscript is `paper/reflexive-equivalence/main.tex`, SHA256
`0f260dc2dbc34a1b608401645cc0d533efe5c189bb67e9689cd92ae04944ce94`.
Its writing-state file calls the current revision R40; the hash above
identifies the actual text inspected. All manuscript line numbers below
refer to that hash. No manuscript edits were made.

## Sources and version control

- Norihiro Hanihara, *Reflexive modules and Auslander-type conditions*,
  [arXiv:2412.19625v1](https://arxiv.org/abs/2412.19625v1),
  submitted 27 December 2024, and
  [v2](https://arxiv.org/abs/2412.19625v2), revised 19 September 2026.
  The live arXiv record checked on 18 October lists v2 as its latest version
  and identifies the correction to Theorem 5.1.
- Local originals were already available through the reference catalog:
  `references/items/arxiv/2412.19625v1/source/reflexive.tex` and
  `references/items/arxiv/2412.19625v2/source/reflexive.tex`.
  Their SHA256 hashes are respectively
  `c9f71b2b626456db67c5e1fbc2fe6537b1ab24359121a58fd31cb3954de19b6a` and
  `ad27ac2c15d608c7d70b799042d1bc11a2dda96bb46767297d3081310c51b32f`.
  The source changes were compared throughout, including statements,
  proofs, hypotheses, and references. Commented-out old arguments in v2
  were distinguished from its active text.
- [Publisher metadata](https://academic.oup.com/imrn/article-abstract/2026/19/rnag218/8859141)
  establishes the journal information above. The publisher full-text route
  failed through the browser and returned HTTP 403 through a direct request.
  Targeted local Benson lookup found no matching reflexive paper; public
  title searches and the author's university profile provided no accessible
  journal copy. The arXiv text is available, but its identity with the
  published text and its numbering are not asserted.

The September [priority check](2026-09-26-121210-priority-check-for-a-paper.md)
already noticed the principal v2 correction. This comparison also checks
the supporting-lemma hypothesis change against the current manuscript.

## What changed mathematically

### Theorem 5.1: the reverse assignment is withdrawn

Assume a two-sided Noetherian ring satisfies the two-sided (2,2)-condition.
Let D be the modules of strong grade at least two: every submodule has
vanishing Hom and Ext¹ into the regular module. For a Serre subcategory
A contained in D, Hanihara constructs an exact structure S(A) on ref Λ
by taking sequences L → M → N for which 0 → L → M → N is exact in
mod Λ and the ambient cokernel of M → N belongs to A.

V1 additionally asserted that the collection A(S) of ambient cokernels
of deflations in an arbitrary exact structure S is a Serre subcategory.
V2 retains the injection A ↦ S(A) and the recovery identity
A(S(A)) = A, but drops the general assertion that A(S) is Serre.
It is inaccurate to describe this as a correction from a bijection to
an injection: v1 already said the assignments need not be bijections.

Locators: v1 lines 791–939; v2 lines 836–992, especially the active
statement at 843–861 and the recovery lemma at 920–945. The former
projective-replacement argument for arbitrary exact structures is
commented out in v2. The repair to Proposition 5.2's composition argument
also corrects the order of terms after applying the contravariant dual.

Our manuscript neither invokes Theorem 5.1 nor uses the reverse
assignment. Its order is on reflexively dense additive subcategories
and algebra enlargements, not on exact structures. Thus the correction
does not affect our order, corner, or leastness arguments.

The comparison with Enomoto's *Classification of exact structures and
Cohen-Macaulay-finite algebras* is retained at v2 lines 990–992:
that classification uses the functor category of the additive category,
whereas Hanihara's construction uses mod Λ. The revision does not
withdraw or correct Enomoto's classification.

### A hypothesis is added to the torsion-module lemma

The lemma labeled `tors` now assumes the (2,1)^op-condition
(v2 lines 700–713). Its conclusion relates dominant dimension at least
two to strong grade at least two for every module C with Hom(C,Λ)=0.
The extra condition justifies treating the relevant Ext¹ modules as
torsion modules.

The abelian-category theorem, Theorem 3.19, is unchanged. In its
converse proof, v2 first uses quasi-abelianness to obtain the stronger
two-sided (2,2)-condition, then applies the corrected lemma
(lines 673–675 and 717–735). In the forward direction, dominant
dimension at least two already supplies the needed conditions.
Our use of Theorem 3.19 therefore acquires no extra hypothesis.

### Morita theory and categorical recognition retain their scope

Theorems 6.2 and 6.3 retain the same hypotheses and conclusions
(v2 lines 1007–1033). They characterize reflexive categories and
equivalences in the quasi-abelian / two-sided (2,2) setting using
generator-cogenerators. The approximation lemma corrects left/right
coherence and explicitly records finite presentation (1064–1078);
the following proof explains why an approximation can be chosen to be
a deflation (1082–1095). Neither imports the withdrawn Section 5 claim.

Remark 6.10 still discusses the limitations of the exact-category
approach and asks for categorical recognition more generally
(1132–1142). The addition of standard-method credit to ARS and the
reference to Rump's maximum exact structure does not add a theorem
constructing a canonical least algebra or an additive reflexive
completion with finite presentation on both sides.

## Comparison with every Hanihara citation in our manuscript

| Manuscript location | Checked v2 source | Consequence |
| --- | --- | --- |
| Related work, lines 398–410 | Theorems 4.1, 6.3 and Proposition 4.2; source 747–775, 1015–1033 | The comparison remains accurate. The two-sided (2,2) hypothesis remains in Hanihara's general Morita theorem; our finite-dimensional leastness theorem does not assume it. |
| Proposition `prop:abelian-ref` and explanation, 1938–1968 | Theorem 3.19, Theorem 4.1, Proposition 4.2; source 673–775 | Statements and conventions still match. The corrected torsion lemma is used under its added hypothesis in Hanihara's proof. |
| Local-base theorem, 2100–2230, through `prop:abelian-ref` | Same abelian-category theorem | The Artinianity and localization applications receive no new restriction from v2. The separate Sumioka attribution remains appropriate. |
| Finite categorical recognition, 2580–2608 | Remark 6.10; source 1132–1142 | The motivating question remains. Our finite-type criterion is not replaced by the revision. |
| Second-syzygy criterion following `prop:qf3`, 2717–2721 | Lemma 3.8, `EX-ker`; source 443–468 | The statement is unchanged; its proof is expanded. The cited grade condition is still the required one. |
| Bibliography, 2902–2905 | Publisher metadata | Replace the preprint entry with the journal citation when implementing the update; check all numbered locators against the journal text first. |

Our completion theorem (723–733), least-algebra equivalence criterion
(1705–1730), and local minimum construction (2100–2230) use additive
restriction, two-sided double centralizers, simple Hom/Ext¹ tests, and
localization. The corrected exact-structure assignment is not a step
in those proofs. The relationship in the existing related-work paragraph
can be retained. This comparison does not establish priority against
sources other than the checked revision.

## Proposed treatment and remaining limitation

No mathematical or related-work rewrite is needed because of arXiv v2.
The sole proposed manuscript change is bibliographic:

> N. Hanihara, Reflexive modules and Auslander-type conditions,
> International Mathematics Research Notices 2026 (2026), no. 19,
> rnag218. DOI: 10.1093/imrn/rnag218.

Implementation status: proposed, not applied. The repository's
published-reference rule requires verifying journal locators before
switching the cited version. That journal-text check is access-blocked;
the substantive comparison above is explicitly with arXiv v2.
No claim catalog or mathematical ledger update follows, and no proof
status is upgraded. No data files were produced.
