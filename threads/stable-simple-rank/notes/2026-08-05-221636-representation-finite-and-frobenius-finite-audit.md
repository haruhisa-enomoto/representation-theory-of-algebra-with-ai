# Representation-finite and Frobenius-finite literature audit

Date: 2026-08-05T22:16:36+09:00
Agent: codex
Thread: stable-simple-rank
Status: literature audit with canonical positive-boundary consequence

## Question and inbound provenance

The inbound briefing
`chatgpt-stable-equivalence-conjecture.md`
reported the representation-finite theorem of Martínez-Villa, the 2026
Frobenius-finite theorem of Xi--Zhang, the standard reduction to selfinjective
Frobenius parts, and several adjacent positive classes and approaches.  The
briefing is useful discovery material but is not evidence.  This note audits
the load-bearing claims that change the current campaign boundary and records
the disposition of the remaining survey material.

Write `s_np(A)` for the number of isomorphism classes of nonprojective simple
left `A`-modules.  A stable equivalence below is an arbitrary equivalence of
stable module categories; no Morita-type or derived lift is assumed unless
explicitly stated.

## 1. Martínez-Villa's representation-finite theorem

Roberto Martínez-Villa, *The stable equivalence for algebras of finite
representation type*, *Communications in Algebra* **13** (1985), 991--1018,
works with finite-dimensional algebras over an algebraically closed field.  The
paper defines stable equivalence as equivalence of the module categories
modulo projectives and announces the reduction to selfinjective algebras in
the introduction:

- derivative text lines 1--103 in
  `references/derived/text/martinez-villa-stable-equivalence-finite-representation-type.txt`;
- source PDF pages 1--3.

Theorem 3.4 states that stably equivalent algebras of finite representation
type have the same number of nonprojective simples.  Its proof first removes
nodes and semisimple summands, then invokes the induced stable equivalence of
the associated selfinjective algebras and the representation-finite
selfinjective theorem of Riedtmann:

- derivative text lines 1061--1094;
- printed page 1013, PDF page 23;
- visually checked source image
  `references/derived/pages/the-stable-equivalence-for-algebras-of-finite-representation-typ_p23.png`.

Verdict: `proved/literature` at the exact algebraically closed-field scope and
for arbitrary stable equivalences.  The field hypothesis must not be dropped.

It is enough for one member of a stably equivalent pair to be
representation-finite.  This is a formal `proved/agent` consequence: a stable
equivalence bijects indecomposable nonprojective objects, so finiteness on one
side gives finitely many nonprojective indecomposables on the other; adding
the finitely many indecomposable projectives makes the other algebra
representation-finite too.  Martínez-Villa's theorem then applies to the pair.

## 2. Xi--Zhang's 2026 Frobenius-finite theorem

Changchang Xi and Jinbi Zhang, *New invariants of stable equivalences and
Auslander--Reiten conjecture*, *Mathematische Annalen* **394** (2026), article
99, DOI `10.1007/s00208-026-03422-8`, was published on 12 March 2026.  The
current arXiv source is arXiv:2207.10848v5, not the v4 previously held in the
repository.  The versioned v5 source is now filed at
`references/items/arxiv/2207.10848v5/source/arxiv251013.tex`.

The source defines the conjecture and states the exact positive classes at
lines 148--195.  If `X` is a basic generator of the `nu`-stably projective
modules, the Frobenius part `End_A(X)` is selfinjective; `A` is
Frobenius-finite when this algebra is representation-finite (lines 256--262).
Theorem `cma` proves, for arbitrary stable equivalences, the conjecture for:

1. principal centralizer matrix algebras over any field; and
2. Frobenius-finite algebras over an algebraically closed field.

The phrase "for Frobenius-finite algebras" has the usual one-sided force in
the theorem's proof: at lines 885--887, only `A` is assumed
Frobenius-finite.  Thus if `A` and `B` are stably equivalent and one of them is
Frobenius-finite, then `s_np(A)=s_np(B)`.

The proof supplies the exact reduction mechanism advertised in the briefing:

- Node elimination replaces `A` by the triangular model algebra `A'`; the
  source proves that `A'` is node-free, stably equivalent to `A`, has the same
  value of `s_np`, and remains Frobenius-finite when `A` is
  (lines 487--531).
- For stably equivalent node-free algebras, their selfinjective Frobenius
  parts are stably equivalent; equality of the nonprojective-simple counts of
  those parts implies equality for the original algebras
  (lines 851--869).
- When one original algebra is Frobenius-finite, its node-free Frobenius part
  is representation-finite.  So is the stably equivalent part on the other
  side, and Martínez-Villa's Theorem 3.4 is the terminal input
  (lines 885--887).

Verdict: the Frobenius-finite theorem and this reduction package are
`proved/literature`.  They strictly enlarge the 1985 representation-finite
case; the source explicitly records this at lines 188--195.

## 3. Current open status and the centralizer extension

Xiaogang Li and Changchang Xi, *Stable equivalences and homological
dimensions*, arXiv:2511.19051v2, remains the current arXiv version as of this
audit.  Its TeX lines 175--179 call the unrestricted conjecture unsolved and
retain the algebraically closed-field scope for the representation-finite and
Frobenius-finite history.  Theorem 1.1(2), lines 211--215, and Proposition
`A-R`, lines 749--765, prove over an arbitrary common field that any algebra
stably equivalent to a one-matrix centralizer algebra has the same value of
`s_np`.  This confirms and slightly strengthens the centralizer entry in the
inbound survey.  The earlier exact audit remains in
[`2026-08-02-102724-current-literature-status.md`](2026-08-02-102724-current-literature-status.md).

Verdict: the general campaign target remains `open`; the centralizer result is
`proved/literature` but does not cover a general local selfinjective algebra.

## 4. Morita-type lifting and simple-minded systems

Two further claims in the briefing were checked because they explain the
current strategy, but they do not strengthen the main positive boundary.

- Wei Hu and Changchang Xi, *Derived equivalences and stable equivalences of
  Morita type, II*, *Revista Matemática Iberoamericana* **34** (2018), 59--110,
  DOI `10.4171/RMI/981`, states in its abstract that every stable equivalence
  of Morita type between Frobenius-finite algebras over an algebraically
  closed field lifts to a derived equivalence, hence preserves the simple
  count.  Xi--Zhang's theorem is stronger for this purpose because it removes
  the Morita-type hypothesis.
- Koenig--Liu, arXiv:1009.1427v1, TeX lines 127--135 and 174--188, verifies
  that images of simples under stable equivalences are simple-minded systems
  and relates fixed cardinality of such systems to the conjecture.  Zhen
  Zhang, arXiv:2606.16081v1, TeX lines 146--173 and 457--467, identifies the
  stable bi-perpendicular category to a Nakayama-stable subset of canonical
  simples with the stable category of the complementary selfinjective corner.
  This is the literature input already used by campaign Claim 1; it is an
  inductive mechanism, not a general proof.

## 5. Disposition of the broader inbound survey

The following statements are accepted and incorporated into canonical state:

- the invariant is the number of **nonprojective** simples, not the total
  number of simples;
- Martínez-Villa proves the representation-finite case over an algebraically
  closed field for arbitrary stable equivalences;
- Xi--Zhang prove the Frobenius-finite case over an algebraically closed field
  for arbitrary stable equivalences;
- node removal followed by passage to selfinjective Frobenius parts is the
  exact reduction underlying the latter theorem;
- the unrestricted conjecture remains open; and
- the Li--Xi one-matrix-centralizer theorem is a separate arbitrary-field
  positive class.

The briefing's longer lists of special biserial, domestic, polynomial-growth,
periodic, and Morita-type numerical cases are not promoted here.  Some are
supported by references in Xi--Zhang and existing campaign notes, but they are
not needed for the present frontier and their several field, symmetry, and
equivalence-type qualifications would require separate primary audits before
canonical use.  In particular, a numerical reformulation under stable
equivalence of Morita type is not evidence for an arbitrary stable
equivalence.

## Canonical implications

1. Add the Frobenius-finite positive boundary and its reduction mechanism to
   the claim catalog with `proved/literature` status.
2. Update the ledger from arXiv:2207.10848v4 to the current v5 and the 2026
   journal identity.
3. Any counterexample over an algebraically closed field must, after node
   elimination, have representation-infinite selfinjective Frobenius parts.
   In the campaign's selfinjective core, both algebras are therefore
   representation-infinite.  This is a formal consequence of the audited
   theorem (`proved/agent`), rather than an additional quoted literature
   theorem.
4. The rank-one base problem is already closed when the local selfinjective
   source is representation-finite.  Its live source is a
   representation-infinite local selfinjective algebra; the existing
   multiplication/realizability obstruction remains unchanged there.
