# The uniserial radical-embedding criterion for triangular algebras

Date: 2026-09-27T18:14:28+09:00
Agent: /root; constructing author: /root/paper_candidates
Status: proved/agent; not independently audited or owner-checked.

The following constructing-author proof is preserved unchanged. It proves
Boldt–Mojiri Conjecture 3.2 in arXiv:0711.3464v1 for every field and every
finite-dimensional split basic triangular algebra. The new direction is
necessity of condition (b); the other implications are identified source
inputs. The argument has no computational dependency. The lead integrated
the author's proof without rechecking it, as requested by the owner.

Original proof SHA256:
`bb9b240148dcdaa97366e4b3773d41bb6bf428a9b5e5c13a3f878b350a300028`.
Original source-screen SHA256:
`977e28d90f17e6ae1601841c06fa01caf879f9b7cfb40c9a954e82d83d7ecaac`.

## Constructing-author proof

# Boldt–Mojiri's irreducible-radical-embedding conjecture

Status: proved/agent. Constructing author: `/root/paper_candidates`,
2026-09-27. This argument has not been independently audited or owner-checked.
It proves the missing implication of Conjecture 3.2 of Boldt–Mojiri,
*On uniserial modules in the Auslander–Reiten quiver*, arXiv:0711.3464v1,
for every field and every finite-dimensional split basic triangular algebra.
Combined with the implications proved in that source, it proves the entire
conjecture. No computation is needed for this proof.

## 1. Exact statement and conventions

Let k be any field and A=kQ/I, where Q is a finite acyclic quiver and I is
admissible. Write J=rad A. Modules are finite-dimensional **left** modules.
Paths are composed from right to left, as in the source. Thus Ae_i is the
projective whose paths start at i.

Let U be a uniserial module with mast

    p = α_(n−1) ... α_1 : 1 → 2 → ... → n.

The vertices on the mast are distinct. Normalize a basis u_1,...,u_n of U
so that α_i u_i=u_(i+1), and U is zero at all other vertices. Put

    p_i = α_(i−1) ... α_1 : 1 → i,     p_1=e_1,
    t_i = α_(n−1) ... α_i : i → n,     t_n=e_n.

In particular t_1=p. For an arrow δ between mast vertices, write c_δ for
its scalar action in this basis. The source defines

- B: arrows from {1,...,n−1} to a vertex outside the mast;
- C: arrows from outside the mast to {2,...,n};
- D: arrows between mast vertices other than the selected α_i.

Conjecture 3.2 says that the radical embedding f:JU→U is irreducible if
and only if U is not simple and both of the following hold:

(a) β p_(sβ) belongs to Jp for β∈B, and
δ p_(sδ) belongs to k p_(tδ) for δ∈D.

(b) There is R⊂J such that the classes rp+J²p, r∈R, form a k-basis of
Jp/J²p, and

    for every γ∈C there is w_γ∈pJ such that
        r t_(tγ) γ = r w_γ      for every r∈R;

    r t_(tδ) δ ∈ k r t_(sδ)     for every δ∈D and every r∈R.

This is the source's printed statement, not a specialization to monomial or
multiserial algebras. The existing proof establishes (a)+(b)⇒irreducibility
and irreducibility⇒(a). Its Theorem 3.5 also establishes

    U ≅ Ae_1/Jp

when the radical embedding is irreducible. Those published-source results
are the only mathematical literature inputs below. The unresolved direction
is irreducibility⇒(b).

## 2. Preliminary consequences of irreducibility

Assume f:M=JU→U is irreducible. Then n≥2: the inclusion 0→U of a simple
module is a split monomorphism. Use Theorem 3.5 and the normalization above
to identify U=Ae_1/Jp, with u_1=e_1+Jp. Consequently Jp annihilates u_1.
The source's condition (a) holds.

There is no arrow δ∈D starting at vertex 1. Indeed (a) would express the
arrow δ as a scalar multiple of p_(tδ). If tδ≥3, that path belongs to J²,
whereas an arrow has nonzero class in J/J². If tδ=2, the distinct arrows
δ and α_1 have linearly independent classes in J/J². Acyclicity rules out
tδ≤1. Both possibilities are therefore impossible. Thus sδ≥2 for δ∈D.

For each γ∈C and δ∈D define paths or path combinations

    q_γ = t_(tγ) γ,
    q_δ = t_(tδ) δ − c_δ t_(sδ).

Both end at n. Each q_γ acts as zero on M because its source is outside
the support of M. Each q_δ also acts as zero on M: at its source the
space is one-dimensional, the first term has scalar action c_δ to M_n,
and the second term has the same action. The path p acts as zero on M
because M_1=0.

## 3. One finite pushout

Put P=Ae_n, and form the finite direct sum of projectives

    T = Ae_1 ⊕ (⊕_(γ∈C) Ae_(sγ)) ⊕ (⊕_(δ∈D) Ae_(sδ)).

Repeated vertices contribute separate summands. Define an A-map d:P→T
by its value at e_n:

    d(e_n) = (p, (q_γ)_γ, (q_δ)_δ).

These elements belong to the indicated summands, since their sources are
respectively 1, sγ, and sδ, and all end at n.

Let ε:P→M be the map e_n↦u_n. It is nonzero and kills JP, since u_n
spans the socle of M. Define

    X = (M⊕T) / {(ε(r),−d(r)) : r∈P},
    j:M→X,   m↦[(m,0)].

This is an ordinary module pushout, so X is finite-dimensional.

First, j is injective. It suffices to check ker d⊂ker ε. Every r∈P has a
unique expression r=a e_n+r' with a∈k and r'∈JP. If d(r)=0, its first
component gives rp=0. Since A is triangular, e_nJP=0. Multiplying rp=0
on the left by e_n therefore gives a p=0. The mast p is nonzero, so a=0
and ε(r)=0.

Second, j does not split. If it had a retraction, restriction of that
retraction to T would give a map v:T→M with v d=ε. For the Ae_1 summand,
v(e_1)=0 because M_1=0. For a γ-summand, v(e_(sγ))=0 because sγ is
outside the support of M. For a δ-summand, v(e_(sδ)) is a scalar multiple
of u_(sδ), and q_δ kills that vector. Thus (v d)(e_n)=0 for every map
v:T→M. This contradicts ε(e_n)=u_n≠0.

There is an A-map h:X→U obtained from f on M, the canonical projective
cover Ae_1→U on the first summand of T, and zero on all other summands.
It is well-defined: these maps take d(e_n) to p u_1=u_n=f ε(e_n), so
they kill every relation (ε(r),−d(r)). We have

    f = h j.

Since f is irreducible and j is not a split monomorphism, h is a split
epimorphism. Choose an A-linear section s:U→X, so h s=id_U.

## 4. A section supplies all path corrections simultaneously

At vertex 1, M_1=0. Also e_1P=e_1Ae_n=0: a path from n to 1 would give
an oriented cycle with p. Hence there are no pushout relations at vertex
1, and X_1 is identified with T_1.

The first summand of T_1 is e_1Ae_1=k e_1. Each δ-summand contributes
zero to T_1: its source sδ≥2 is on the mast, so there is no path from
sδ back to 1. Only the γ-summands can contribute additional components.
Since h s(u_1)=u_1, the unique representative of s(u_1) at vertex 1 is

    z = (0; e_1, (v_γ)_γ, (0)_δ),
    v_γ ∈ e_1Ae_(sγ).

Here each v_γ is a linear combination of paths from sγ to 1. Because
sγ is outside the mast, sγ≠1, and therefore v_γ∈J.

Choose arrows β_1,...,β_m starting at n such that

    β_i p + J²p,  i=1,...,m,

form a basis of Jp/J²p. Such arrows exist because the arrows generate
J/J². If Jp/J²p=0, take R empty and (b) is already satisfied.
Otherwise put a_i=β_i p and y_i=t(β_i). Since a_i∈Jp and Jp u_1=0,
A-linearity of s gives a_i z=0 in X. The representative of a_i z in
M⊕T is

    (0; a_i, (a_i v_γ)_γ, (0)_δ).

By the definition of the quotient X, there exists r_i∈P such that

    ε(r_i)=0,
    r_i p = a_i,
    r_i q_γ = a_i v_γ      for every γ∈C,
    r_i q_δ = 0           for every δ∈D.

The harmless sign in the quotient relations is absorbed by replacing
r_i by −r_i. Replacing r_i by e_(y_i)r_i preserves all these equations.
Acyclicity implies y_i≠n, so the resulting r_i belongs to

    e_(y_i) A e_n ⊂ J.

Set R={r_1,...,r_m}. Since r_i p=β_i p, its required classes form the
chosen basis of Jp/J²p. For every γ set

    w_γ = p v_γ ∈ pJ.

Then, for every r_i∈R,

    r_i t_(tγ) γ = r_i q_γ
                  = a_i v_γ
                  = r_i p v_γ
                  = r_i w_γ.

The SAME v_γ, taken from the one section s, works for every i. This is
precisely the simultaneous quantifier required in (b)(i).

Finally r_i q_δ=0 says

    r_i t_(tδ) δ = c_δ r_i t_(sδ),

which proves (b)(ii), including its stronger normalized scalar equality.
This proves the missing implication and completes Conjecture 3.2. ∎

## 5. Evidence scope and discovery calculations

The proof works over every field, including F_2, and covers the full
finite-dimensional split basic triangular scope of the printed conjecture.
It does not assert a cyclic-quiver analogue. The proof uses no classification,
AR-sequence formula, representation-finiteness hypothesis, or computational
census. In particular, the map j above is proved directly to be nonsplit;
it is not being assumed to be an almost-split map.

Before finding the pushout, author-run QPA probes tested 67 relation spaces
on a four-vertex shape over F_2 and 4,489 pairs of relation spaces on a
five-vertex shape with one bypass and an incoming correction. All agreed
with the conjecture; the second family had 2,651 positive presentations,
including projective degenerations. These are disposable bounded discovery
calculations, not load-bearing evidence or a computational proof. Their
programs and output remain in this scratch directory. The backend preflight
passed using qpa-rust 0.1.0 over GF(5), and the probes used GF(2).

A separate finite certificate is unnecessary for this theoretical proof.
No independent mathematical audit or owner check has been performed.


## Original author source screen

The subsequent supplement below closes the thesis-access gap described
in this frozen screen. All six distinct citing works were ultimately
screened; the journal-final access and citation-coverage limits remain.

# Boldt–Mojiri Conjecture 3.2: source and eligibility screen

Checked by `/root/paper_candidates`, 2026-09-27. This is a source screen,
not an independent mathematical audit of the constructing proof.

## Source identity and exact scope

Axel Boldt and Ahmad Mojiri, *On uniserial modules in the Auslander–Reiten
quiver*, arXiv:0711.3464v1 (21 November 2007); Journal of Algebra 319(5)
(2008), 1825–1850, DOI 10.1016/j.jalgebra.2007.11.026.

Official current history: https://arxiv.org/abs/0711.3464 . On the check
 date it lists only v1. The versioned source is
`references/items/arxiv/0711.3464v1/source/arxiv-source.tex`.
Root fetched it serially; archive SHA256:
`67e223b654fb659c252660a49a164e2d2861c7d81185dfeb27fe8324924c40f2`.

Exact locators in that TeX:

- Standing conventions, arbitrary field, finite bound quiver, left modules:
  lines 147–171.
- Mast, arrow sets B,C,D and normalized representation: lines 257–325.
- Formally labelled Conjecture 3.2: lines 336–359. It is attributed there
  also to Boldt's thesis Conjecture 1.2.1.
- Existing sufficiency proof: lines 362–483.
- Existing necessity of (a), Theorem 3.5, including U=Ae_1/Jp:
  lines 553–694, statement at 555–565.
- Existing special cases and discussion: Remark 3.7 at 772ff; Section 4
  begins 811ff (multiserial); Section 5 proves the monomial case.

The HTML rendering https://arxiv.org/html/0711.3464v1 independently shows
the formal label and statement at lines 98–116, and explicitly describes
the missing necessity of (b) in the introduction and around the statement.
This rendering was used to discover the target; the preserved TeX is the
controlled statement locator.

The publisher page confirms journal identity and abstract, but full text
was inaccessible (HTTP403). The author's research page
https://axelboldt.github.io/research.html describes publication with some
modifications. Therefore the present target is explicitly the recorded,
current arXiv-v1 Conjecture 3.2; this screen does not assert that the
journal text is byte-for-byte identical or verify its final numbering.
Targeted Benson searches in the relevant ba/be/bi author ranges found no
journal copy. Root may append any later journal-source comparison separately.

## Internal ownership and settled screening

The catalog lookup for 0711.3464 initially returned no item. Searches for
0711.3464, Boldt, Mojiri and the irreducible-uniserial phrases found no
closure or allocated attack. The only relevant prior source use was the
September 6 ARS maximal-uniserial-length criterion note and its union ledger:
it screened this paper's abstract as unrelated to ARS P4. That distinct P4
closure is not reused here. The homological ledger and compact settled
index exclude earlier campaign closures; none is Conjecture 3.2.

This target is a formal Conjecture directly about irreducible maps of
finite-dimensional algebra modules. It is not a Question/Remark, cluster
algebra claim, pure combinatorics claim,.
Root explicitly allocated it to this constructing author.

## Forward citations

Command:

    uv run python tools/reference_citations.py arxiv:0711.3464v1 --json

Output:
`boldt-mojiri-citations.json` in this directory.
Both providers resolved the correct paper and exhausted pagination:
Semantic Scholar 6/6, OpenAlex 6/6, merged 7 records. Semantic Scholar
briefly retried HTTP429 before completing successfully. Provider coverage
is not a guarantee of comprehensive bibliography coverage.

The 7 records represent 6 apparent distinct works: the 2020 Serna thesis
is duplicated because the two providers supply different author-name forms
and no shared DOI/arXiv identifier.

| Citing work | Primary source screen and relevance |
|---|---|
| Cañadas–Serna–Gaviria, *Zavadskij modules over cluster-tilted algebras of type A* (2022), DOI10.3934/era.2022175 | Publisher full PDF https://aimspress.com/aimspress-data/era/2022/9/PDF/era-30-09-175.pdf and abstract. Main Theorems7,9 characterize Zavadskij modules; no Conjecture3.2 closure located. This was screened as a citation, not selected as a cluster target. |
| D'Este–Kaynarca–Keskin Tütüncü, *Extensions of uniserial modules* (2020), DOI10.4171/rsmup/57 | Primary full text https://www.numdam.org/item/10.4171/rsmup/57.pdf, especially pp73–75 and Theorem2.1. The subject is decomposability of extensions with uniserial ends. The Boldt–Mojiri citation is to Theorem6.1, not to the radical-embedding criterion. No matching closure located. |
| Serna/Vanegas, *Some combinatorial topics in representation theory of algebras and its applications* (2020), two records | Full text and precise institutional item not located. SS70f2425e636f57e6e008f4a382b891c7725a24b5, OA W3088339959. This is an explicit unscreened coverage gap. |
| D'Este–Kaynarca–Keskin Tütüncü, *Isomorphism problem for uniserial modules over an arbitrary ring*, arXiv1910.06173v1 | Local TeX, intro around72 and the complete result statements; primary HTML https://arxiv.org/html/1910.06173v1, Theorems2.2,2.11. Concerns isomorphism criteria via compositions/fixed points. Boldt–Mojiri is cited as background, with no irreducibility-conjecture closure located. |
| Green–Schroll, *Brauer configuration algebras: A generalization of Brauer graph algebras*, arXiv1508.03617v3 | Primary HTML https://arxiv.org/html/1508.03617v3, introduction and its [BM] citation around69. The citation concerns definitions/history of multiserial algebras. Main results concern symmetric Brauer configuration algebras; no matching closure located. |
| Green–Schroll, *Multiserial and special multiserial algebras and their representations*, arXiv1509.00215v2 | Primary HTML https://arxiv.org/html/1509.00215v2, introduction around58–73 and TheoremsA–C. [BM] is cited for a broader multiserial definition. No matching closure located. |

Focused searches for Boldt–Mojiri plus conjecture, and for uniserial
Conjecture3.2 plus irreducible, found the original paper and neighboring
work but no exact resolution. This is an apparently eligible recorded
conjecture under the stated screen, not certification of publication
priority. The inaccessible journal-final text, unscreened thesis and
inherent citation-graph coverage limits must remain visible.

## Constructing result

`proof.md` supplies the full new implication irreducibility⇒(b), over every
field, by one finite module pushout. Together with the implications already
proved in the source, it proves the entire printed Conjecture3.2 in its
stated bound-quiver scope. It is `proved/agent`, not independently audited
or owner-checked. The bounded QPA searches were discovery only; the
argument contains no computational dependency requiring a finite certificate.


## Supplemental thesis source screen

Original supplement SHA256:
`b33b562c3adce3c5d487592a1035234b327f49541f14ac6b320bafd7d800d498`.

# Supplemental screen of the Serna Vanegas thesis

Source screen by `/root/paper_candidates`, 2026-09-27. This supplements the
frozen `source-screen.md`; neither that file nor `proof.md` was changed.
No mathematical proof audit was performed.

The two previously unscreened citation records refer to the same thesis:
Robinson Julian Serna Vanegas, *Some combinatorial topics in representation
theory of algebras and its applications*, Universidad Nacional de Colombia,
doctoral dissertation, February 2020. The PDF title pages verify the full
author name, title, degree, institution and date. The citation providers instead supply March 4, 2020; this screen uses
the February date printed on the thesis title pages.

- Institutional item: https://repositorio.unal.edu.co/handle/unal/75823
- Primary PDF: https://repositorio.unal.edu.co/bitstreams/3afb3fb9-afb8-46f0-847e-5ba1426f67ca/download
- Preserved original: `references/items/papers/serna-2020-combinatorial-topics/original/thesis.pdf`
- Original SHA256: `8bf7eda22fe8010c8d50136a40be7ff90f664a699ff8a15c8ed3da57c8262826`
- Prepared text: `references/derived/text/serna-2020-combinatorial-topics.txt`
- Preparation metadata: `references/derived/text/serna-2020-combinatorial-topics.metadata.json`
- Text SHA256: `2589caf8023a2aec2d4ac5592b7257144c3a2f18358de41ac0f0ffe7cded3c5c`

The source was downloaded directly from the institutional bitstream. Text was
prepared by the repository helper, without a direct extractor invocation:

    uv run python tools/prepare_reference.py references/items/papers/serna-2020-combinatorial-topics/original/thesis.pdf --slug serna-2020-combinatorial-topics --mode extract

All 98 PDF pages were extracted. The derivative contains occasional NULs,
so searches used `rg -a`; the original and derivative were not modified.

## Relevant statements and exact citation use

The thesis abstract (PDF p3; text lines30–66), introduction and chapter
outline concern socle-projective representations, Zavadskij modules,
Dynkin AR-orbit enumeration and visual cryptography. The relevant
uniserial work is Chapter3, particularly §3.2.

On printed p47 (PDF p61; text lines3785–3860), §3.2 introduces masts and
cites Boldt–Mojiri as bibliography item[13] for elementary facts about
masts, repeated vertices and the socle of a uniserial module. The cited
facts are explicitly listed there. Bibliography item[13] is verified on
printed p81 (PDF p95; text lines7027–7028).

The main results in this chapter are:

- Theorem3.5, printed p48 (PDF p62; text3876ff): characterization of
  indecomposable Zavadskij modules via uniseriality and absence of repeated
  mast vertices.
- Corollary3.6 and Theorem3.7, printed p49 (PDF p63; text3934–3965): tree
  quiver enumeration and the condition for direct sums of such modules to
  remain Zavadskij.
- §3.3: enumeration of Zavadskij modules over Dynkin algebras.

The future-work page, printed p80 (PDF p94; text6977–7000), asks neighboring
questions about projective dimensions and other rings. It does not state
or resolve the irreducible-radical-embedding criterion.

A full-text search for Boldt, Mojiri, conjecture, irreducible and radical
embedding was followed by reading the relevant Chapter3 statements and
citation passages. The only conjecture occurrences concern Brauer–Thrall;
irreducibility elsewhere is background AR theory and unrelated geometric
models. No proof, refutation, or claim resolving Boldt–Mojiri Conjecture3.2
was located.

Thus the thesis closes the specific unscreened citation gap: all seven
provider records (six distinct works) have now had a primary-source
relevance screen, with no exact prior closure located. The inaccessible
journal-final version of Boldt–Mojiri, citation-graph coverage limits and
absence of publication-priority certification remain as stated in the
frozen source screen.


## Canonical implications

- Homological-implications Claim 204 records the full printed criterion as
  `proved/agent` over every field.
- The sixteenth resolution campaign is complete at constructing-agent
  evidence level. Independent audits and owner checking remain deferred.
- The implication map and settled-conjecture index link this result.
- No manuscript was edited and no separately owned target was resumed.

The [source manifest](../../../results/homological-implications/boldt-mojiri-radical-embedding.md)
records the durable citation output and its hash. The literature screen
identifies access and graph-coverage limits; it is not a publication-priority
certification.
