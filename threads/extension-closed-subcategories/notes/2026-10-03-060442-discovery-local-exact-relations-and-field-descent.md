# Discovery checkpoint: local exact relations and scalar extension

Date: 2026-10-03T06:04:42+09:00
Agent: Codex, Windows/WSL delegated discovery cycle
Status: question dossier; the scalar-extension reduction in Section 4 is proved/agent, not independently audited or owner-checked. No novelty certification.

Assumed background: finite-dimensional representations, short exact sequences, extension-closed subcategories, and Grothendieck groups. All representations below have maps in the direction of the arrows. No manuscript, new thread, or full-resolution campaign is begun.

## 1. Outcome and honest novelty boundary

This cycle did not find a genuinely new, well-screened conjecture to promote. The most promising surviving explanatory question is the existing local-to-global exact-relation problem for representation-finite string algebras. It is already formulated in the October 2 notes; it must not be advertised as newly originated here.

The useful refinement is that a proof of the elementary presentation over algebraically closed fields would automatically settle all fields. The obstruction is therefore not an extra finite-field descent problem. A smaller diagnostic question is whether scalar extension can change the Grothendieck monoid while leaving the string support, intrinsic simples, and Jordan--Hoelder answer unchanged. Section 4 explains the precise relationship, without claiming to answer this diagnostic question.

The current user request authorizes a bounded fresh comparison of unfinished discussions. Earlier monoid work was superseded as the owner's campaign priority by the intrinsic-simple/Jordan--Hoelder task, now resolved at agent level. This note neither reinstates that old campaign nor changes owner direction.

## 2. Three genuinely different phenomena screened

### A. Closure knows less than an individual exact sequence

Repository entry: [actual middle terms](2026-09-15-224705-actual-extension-middle-terms-from-ar-data.md), especially its D4 example. For the inward D4 star, the highest-root module has three distinct central lines. An extension by the central simple with thin full-support quotient requires a fourth line. It fails over F2 and exists over F4, although the marked split Dynkin AR graph is the same.

Explanatory question: what extra information beyond the AR closure data controls an actual prescribed middle term?

Screen: the finite-field discrepancy is already Bongartz's warning after Theorem 4.5, *On degenerations and extensions of finite dimensional modules*, Adv. Math. 121 (1996), 245--287, p. 263, DOI https://doi.org/10.1006/aima.1996.0053. The existing note explicitly recognizes this. Read primary derivative `references/derived/text/bongartz-degenerations-extensions.txt`, lines 939--947. This cycle used the warning only as a known boundary; it did not re-audit the theorem. The larger fixed-algebraically-closed-field AR reconstruction problem remains open in the repository. No new mechanism appeared here, so do not revive the broad reconstruction campaign on this evidence.

### B. Separate silting realizations can be jointly incompatible

Repository entry: individually silting cuts. Over the radical-square-zero diamond with paths ac=bd=0, the cuts C=add S1 and K=add(B12 + P3 + S4) each have a three-term silting realization and have an actual joint realization, but no joint silting realization. This is an existing proved/agent result, not independently rechecked here.

Explanatory question: which compatibility of the derived realizing data is invisible to individual cut recognition?

The known example already has a mechanism: in a source-deleted common-heart algebra B with arrows q:3->v and x,y:v->4, relation xq=0 in function-composition notation, the shear y -> y+t*x fixes every tau-rigid isomorphism class. Thus x being surjective forces y to be surjective, contradicting the requested cuts. The rigidity input is Adachi--Iyama--Reiten, *tau-tilting theory*, https://arxiv.org/abs/1210.1036v4, `source/TAUTILTING5.tex` lines 153--156 (algebraically closed field and left-module convention), 2405--2412 (g-vector injectivity). These source statements were read in this cycle. The repository proof uses the opposite algebra for right modules and a separate scalar-extension argument for arbitrary fields.

Screen: repeating the shear construction or the tautological statement that some compatible realizing data must exist would add nothing. A finite intrinsic criterion remains a serious question, but no discriminating new construction emerged in this cycle. Keep it as background rather than fabricate a new symmetry theory.

### C. Local string operations recover closure and JHP, but may not recover all exact relations

Repository entry: [elementary Grothendieck relations](2026-10-02-224214-elementary-grothendieck-relations.md), [mixed extension](2026-10-02-225406-mixed-extension-and-monoid-frontier.md), and [intrinsic simples](2026-10-03-000616-cut-propagation-and-string-simples.md).

This is the preferred surviving question. It connects actual exact-category structure, covering theory, and the established string calculus, rather than asking for another list of examples. Its positive answer would give a presentation retaining noncancellative information that K0 discards. A negative answer would expose exact relations that all the presently successful local tests miss.

## 3. Precise question and the motivating example

Let A=kQ/I be a representation-finite string algebra with monomial relations, and C an additive, summand- and extension-closed full subcategory of mod A. Define M(C) to be the commutative monoid on indecomposable isomorphism classes, subject to [E]=[U]+[V] for every short exact sequence in C. Define P(C) using just the usual admissible arrow and overlap short exact sequences whose terms are in C. These are existing objects from the October 2 note, not new terminology.

**Question (already open in the repository): is the canonical surjection P(C)->M(C) always an isomorphism?** A stronger, useful route asks whether every exact sequence can be assembled by a forward chain of elementary arrow/overlap extensions, with common direct-sum contexts and without adjoining or cancelling extra summands.

The distinction is real. In the existing algebra with loop a:0->0, tail b:0->1, c:1->2 and a^2=0, there are indecomposable strings U,V,E with an exact sequence 0->U->E->V->0 whose middle is not an elementary middle for these endpoints. Nevertheless two elementary sequences have middles P+S and E, giving U+V=P+S=E. The full matrices and all-field proof are in the mixed-extension note. Thus the question concerns resolving mixtures of extension classes, not constructing another Ext basis.

Current evidence (inherited, not upgraded): forests have the elementary presentation; arbitrary finite-type string supports have the integral group presentation; finite covers give d[E]=d([U]+[V]) in P(C), but extracting a root in a monoid is invalid. The October 2 probes are scratch-only finite evidence, not certified calculations. This cycle ran no new census and did not audit those proofs or probes.

## 4. A bounded discriminating argument: the all-field statement reduces to algebraically closed fields

**Reduction.** Fix k, a field extension L/k, and the monomial presentation above. Let S be the string support of C. Let C_L be the additive category on the same strings over L. If P(C_L)->M(C_L) is an isomorphism, then P(C)->M(C) and the scalar-extension map M(C)->M(C_L) are isomorphisms. The corresponding sufficient forward-chain assertion also descends.

**Proof.** A representation-finite string algebra has finitely many strings and no bands. These facts depend on the bound quiver, so persist over L. Its indecomposables over either field are exactly the same string words modulo inversion, and scalar extension preserves their labels and multiplicities. Arrow/overlap sequences, including repeated occurrences and the test against all monomial relations, have the same word-level rules over both fields; their standard maps use only 0, 1 and -1 and are valid in every characteristic.

C is closed under these elementary operations. The existing all-field local closure theorem, [local extension closure](2026-10-02-220233-local-extension-closure-for-finite-string-algebras.md), therefore implies that C_L is extension-closed as well. This is a load-bearing dependency on the existing agent theorem; it is not silently inferred for arbitrary scalar extensions of exact categories.

Write F=N^(S), and let R_el, R_k, R_L be the congruences generated respectively by elementary sequences, all k-exact sequences, and all L-exact sequences. Exactness of field extension and the common string labels give

    R_el subset R_k subset R_L.

Consequently there are surjections

    P=F/R_el -> M(C)=F/R_k -> M(C_L)=F/R_L.

The assumed elementary presentation over L says R_L=R_el. Both inclusions are then equalities. This proves the assertion. For forward chains, take the chain of string words over L and perform the same elementary moves over k. Every intermediate string remains in S. No descent of the actual maps of the original extension, no cancellation, and no extraction of roots is used.

Taking L to be an algebraic closure establishes the promised reduction. In particular, any counterexample to the elementary presentation over a small field remains a counterexample after algebraic closure. This does NOT assert that individual exact sequences or Ext-orbits descend. It also does NOT establish the elementary presentation, or prove field invariance of M(C) without the displayed hypothesis.

Evidence: proved/agent deduction conditional on the explicitly cited existing local-closure theorem and the standard string classification. This is a proof-internal reduction and does not warrant a new numbered catalog claim.

## 5. Primary-literature screen

The following statements, rather than titles or abstracts alone, were inspected.

- Brüstle--Douville--Mousavand--Thomas--Yildirim, *On the combinatorics of gentle algebras*, https://arxiv.org/abs/1707.07665v2. Local `source/arxiv-source.tex`, line 205 fixes an arbitrary field; lines 1915--1947 construct elementary sequences and state the Ext-basis theorem. The source addresses a vector-space basis for gentle Ext, not the proposed congruence for all finite-type string exact subcategories.
- Mariano Suarez-Alvarez, *A simple homological characterization of string algebras of finite representation type*, https://arxiv.org/abs/2105.02948v1, local `source/arxiv-source.tex:202-220`: over an algebraically closed field, finite-type string algebras have at most two indecomposable summands in a binary extension middle. This does not supply a chain or monoid relation. Published bibliographic identity: Algebr. Represent. Theory 26 (2023), 1759--1772, https://doi.org/10.1007/s10468-022-10154-1. A different DOI shown by the local lookup was not used.
- Judith Marquardt, *Degenerations of families of bands and strings for gentle algebras*, https://arxiv.org/abs/2507.13945v3. Local `source/sections/preliminaries.tex:9` assumes algebraic closedness; `sections/introduction.tex:19-31` states the scope and lack of a converse; `sections/outlook.tex:9` explicitly leaves completeness of the local degeneration moves open. These are degeneration assertions; the exact-category question cannot be replaced by that larger order. The newer published listing does not by itself supply a proof of the missing assertion.
- Haruhisa Enomoto, *The Jordan--Hoelder property and Grothendieck monoids of exact categories*, https://arxiv.org/abs/1908.05446v3, local `source/arxiv-source.tex:3031-3168`. The finite-indec example records distinct intrinsic simples with 2a=a+b=2b. These read source relations explain why equality after coprime multiplicities or in group completion is insufficient. No new verification of its entire exact-category construction was performed.

The earlier note already screened Zwara's representation-finite biserial degeneration results. This cycle consulted its local OCR for orientation only, not as new theorem evidence; no load-bearing formula is taken from unchecked OCR.

No forward-citation audit was rerun: this is neither allocation of a paper-stated open conjecture nor a claimed novel resolution. The October 2 note records its own bounded source search. The present comparison rules out the named ready-made shortcuts; it does not certify novelty or exhaustive current literature coverage.

## 6. Recommended next step and stopping rule

Do one structural construction over an algebraically closed field: choose a mixed extension of two strings and seek a strictly decreasing measure allowing one elementary replacement while preserving its final middle and the selected support. Start from the existing loop-and-tail two-move example as a required acceptance test, not a new benchmark. The measure should survive repeated occurrences and long monomial relations; endomorphism dimension is a plausible termination measure, but existence of the first correct move remains unproved.

An explicit extension relation outside the elementary congruence would also be decisive. A failed forward-chain search alone would refute only the stronger route, not P(C)=M(C). More small-algebra censuses, a rebranding of the known Ext basis, general Hom-order inequalities, or the coprime-cover group argument do not change confidence in the missing step.

If the next bounded attempt cannot produce either a local reduction lemma or a specific invariant separating the two monoid classes, return this lead to background. The current deliverable is the explanatory question and its sharper scope, not a theorem manufactured to justify a cycle.

## Canonical implications

Add a short pointer under current opportunities recording the algebraic-closure reduction and its dependency. Do not change thread status, owner priorities, or numbered claims. No data files or verification scripts were produced in this cycle.
