# A two-stratum counterexample to the εT-conjecture

Date: 2026-09-27T14:36:00+09:00
Agent: /root, preserving the construction and proof of /root/fresh_candidates

Evidence: `proved/agent`. The connected two-stratum construction and proof
below were developed by `/root/fresh_candidates`, following `/root`'s
suggestion to compare finite homological dimension with the prescribed
tilting filtrations. No independent mathematical audit or owner check has
been performed.

## Exact target

Brundan–Stroppel, *Semi-infinite highest weight categories*,
arXiv:1808.08022v4, Conjecture 4.15 (`wakconj`), states that for a finite fully
stratified category R and any sign function ε, an indecomposable ε-tilting
object Tε(b) has finite projective dimension if and only if it belongs to
Tilt₊(R), and finite injective dimension if and only if it belongs to Tilt₋(R).

The current versioned source is
`references/items/arxiv/1808.08022v4/source/arxiv-source.tex`:

- Standard and proper standard objects, and their duals: lines 330–375.
- Fully stratified categories: lines 449–485.
- Tiltε(R) = Δε(R) ∩ ∇ε(R): lines 5872–5876.
- Labeling of indecomposable ε-tilting objects: lines 5899–5919.
- Conjecture: lines 6575–6580.
- The paper's result with extra hypotheses on the strata: lines 8215–8238.

Here Δε(R) and ∇ε(R) denote the objects with finite flags by ε-standard and
ε-costandard objects. Tilt₊ and Tilt₋ use the constant positive and negative
sign functions, respectively. They are specified filtration classes.

**Counterexample.** Over C, take the category of right modules over the
six-dimensional path algebra of 1 → 2 → 3, stratified by the two levels
{1,2} < {3}. This is a connected, finite, fully stratified category. For the
sign function ε = (−,+), its object Tε(1) = S₁ has projective dimension one
but does not belong to Tilt₊. In the same category T₊(2) = S₂ has injective
dimension one but does not belong to Tilt₋. Thus both finite-dimension
implications in the conjecture fail.

## The category and its strata

Let k = C and B = kQ for Q = (1 → 2 → 3), with traversal-order path
multiplication. Write R = mod-B for finite-dimensional right B-modules.
To match the paper's left-module convention exactly, set A = Bᵒᵖ; then
R = A-fdmod. Thus the source's ambient finite-abelian-category hypothesis
is satisfied. The algebra B is connected, hereditary, and has basis the
three vertex idempotents, the two arrows, and their composite. Its dimension
is six.

Write [r,s] for the representation with a one-dimensional space at each
vertex r,r+1,…,s and identity maps on the intervening arrows. In particular
Sᵣ = [r,r]. The indecomposable projectives and injectives are

    P₁=[1,3],  P₂=[2,3],  P₃=S₃;
    I₁=S₁,     I₂=[1,2],  I₃=[1,3].

Let the stratification poset be Λ = {λ < μ}, and put
ρ(1)=ρ(2)=λ and ρ(3)=μ. The lower Serre subcategory R≤λ consists of modules
supported on {1,2}; it is the category of representations of 1 → 2.
The upper stratum Rμ = R/R≤λ is equivalent to finite-dimensional vector
spaces, detected by evaluation at vertex 3. In particular, there are two
genuine strata and the lower stratum is nonsemisimple.

The definitions give the following table:

| Label b | Δ(b) | Δ̄(b) | ∇(b) | ∇̄(b) |
|---|---|---|---|---|
| 1 | [1,2] | S₁ | S₁ | S₁ |
| 2 | S₂ | S₂ | [1,2] | S₂ |
| 3 | S₃ | S₃ | [1,3] | [1,3] |

Indeed, Δ(b) is the largest quotient of P_b supported on strata at most
ρ(b), and ∇(b) is the largest submodule of I_b with the corresponding
support. For a lower label, a proper standard or proper costandard cannot
have any composition factor other than its prescribed head or socle: there
are no lower strata. This gives the first two rows. For label 3, Δ(3)=S₃,
whereas ∇(3)=I₃; both of its other composition factors belong to the lower
stratum, so ∇̄(3)=I₃ as well.

## Full stratification

For the constant positive sign, the ε-standards are Δ(1), Δ(2), Δ(3).
The projectives have the required standard flags, as exhibited by

    0 → S₃ → P₁ → [1,2] → 0,
    0 → S₃ → P₂ → S₂ → 0,
    P₃ = S₃.

Every flag section has stratum at least that of the head of the projective:
the S₃ section is in the upper stratum, and the other sections are in the
lower stratum. This proves the paper's condition (PΔ₊).

For the constant negative sign, the ε-standards are the proper standards,
which are precisely S₁, S₂, S₃. Composition series of P₁ and P₂ only use
strata at least λ, while P₃ only uses μ. Hence (PΔ₋) holds as well.
By definition, R is fully stratified.

## Failure of the projective-dimension assertion

Take ε(λ)=− and ε(μ)=+. From the table,

    (Δε(1),Δε(2),Δε(3)) = (S₁,S₂,S₃),
    (∇ε(1),∇ε(2),∇ε(3)) = (S₁,[1,2],[1,3]).

Thus S₁ has both flags of length one and is ε-tilting. Its Δε-flag begins
with Δε(1)=S₁, and its ∇ε-flag ends with ∇ε(1)=S₁. The classification and
uniqueness of the labeled indecomposable tilting objects therefore identify
it as Tε(1). It is indecomposable since it is simple.

Its minimal projective resolution is

    0 → P₂ → P₁ → S₁ → 0.

The first map identifies P₂ with rad P₁. Since S₁ is not projective,
pd S₁ = 1.

For S₁ to belong to Tilt₊, it would in particular need a Δ-flag. Any
filtration of a simple object with nonzero sections has just one section.
But S₁ is not isomorphic to any of [1,2], S₂, S₃, the three standards.
It therefore has no Δ-flag and is not in Tilt₊. This disproves the
projective-dimension implication of the conjecture.

## Failure of the injective-dimension assertion

For the constant positive sign, Δ₊(2)=Δ(2)=S₂ and
∇₊(2)=∇̄(2)=S₂. The same length-one-flag characterization shows
T₊(2)=S₂. Its minimal injective coresolution is

    0 → S₂ → I₂ → I₁ → 0.

Here I₂=[1,2], and S₂ is its socle. Since S₂ is not injective,
id S₂ = 1.

The negative costandards are ∇(1)=I₁, ∇(2)=I₂, ∇(3)=I₃. An extension
of injectives splits, so a module has a ∇-flag exactly when it is injective.
Since the negative standards are all the simples, this also gives
Tilt₋ = inj R. In particular S₂ does not belong to Tilt₋. Equivalently,
its simplicity and the table already show that it has no ∇-flag.

This refutes the injective-dimension implication too. The argument uses no
field-specific identities, although C is enough to satisfy the paper's
standing hypotheses. It concerns the stated filtration classes and does
not assert a counterexample to the classical Wakamatsu tilting conjecture.

## Exact certificate

The fixed certificate uses source-faithful Python QPA, `qpa-rust` 0.1.0,
over F₃, with right modules and traversal-order path multiplication.
The author-run preflight passed. The hand proof above supplies the C
statement independently of finite-field computation.

Program:
`experiments/homological-implications/epsilon_tilting_counterexample.py`.
Local data:
`data/homological-implications/epsilon-tilting-counterexample.json`.

```sh
uv run python experiments/homological-implications/epsilon_tilting_counterexample.py --write data/homological-implications/epsilon-tilting-counterexample.json
uv run python experiments/homological-implications/epsilon_tilting_counterexample.py data/homological-implications/epsilon-tilting-counterexample.json
```

The certificate checks the algebra dimension; projectives and injectives;
the standard-flag short exact sequences; the two witness dimensions;
pd S₁=1 and ΩS₁=P₂; id S₂=1; and the simple-object obstructions to a
standard or costandard flag. The input specification is fixed, and the
checker compares all computed output against the saved data. No broad
search or representation census is involved.

## Exact source and selection eligibility

The source is Jonathan Brundan and Catharina Stroppel, *Semi-infinite
highest weight categories*, arXiv:1808.08022v4 (10 July 2021), published as
Memoirs of the American Mathematical Society 293, no.1459 (2024),
DOI 10.1090/memo/1459. The official arXiv page still identifies v4 as
current: https://arxiv.org/abs/1808.08022v4.

The formal Conjecture 4.15, labelled `wakconj`, is at lines 6575–6580 of
`references/items/arxiv/1808.08022v4/source/arxiv-source.tex`. It asserts,
for a finite fully stratified category and any sign function epsilon,
that an indecomposable epsilon-tilting object has finite projective
(respectively injective) dimension precisely when it belongs to the
positive (respectively negative) tilting subcategory. Its formulation
does not assume simple or local strata, a duality, or a nonconstant sign.
The source introduces finite-dimensional left-module categories over an
algebraically closed field in its introduction. The representation
category in the proof is realized with this handedness by taking the
opposite of the displayed traversal-order path algebra.

Load-bearing definition locators in that version are:

- lines 330–375: standard, proper standard and signed objects and flags;
- lines 452–485 and 2879–2901: fully stratified categories;
- lines 5873–5877: the epsilon-tilting subcategory as the intersection
  of the two flag categories;
- lines 5900–5921: the classification and labels of its indecomposables.

The explicitly stated singleton-stratum observation at lines 483–485
motivated the initial construction. The durable counterexample instead
uses a connected algebra with two nonzero strata and a nonsemisimple lower
stratum. The source's Lemma 4.38 proves the conjecture only with extra
conditions on the strata. The target is the displayed general assertion;
this result does not refute the ordinary Wakamatsu Tilting Conjecture.

The local settled-conjecture index, thread ledgers and claim catalogs,
and targeted note searches showed no prior internal closure or allocated
ownership for `wakconj`, the source identifier or this assertion.
The subject is directly finite-dimensional algebra representation theory.

## Later-literature screening

Before accepting this as a new campaign result, /root ran

```bash
uv run python tools/reference_citations.py arxiv:1808.08022v4 --json
```

The complete output is preserved in
`data/homological-implications/brundan-stroppel-epsilon-tilting/citations.json`.
Semantic Scholar correctly resolved the source and retrieved 54 citing
records; OpenAlex correctly resolved it and retrieved 26. Both exhausted
pagination. Deduplication produced 65 records. These counts describe the
providers' retrieved graphs, not universal literature coverage.

The titles were screened for plausible settlements of the finite
fully-stratified tilting assertion. The following particularly relevant
later primary sources were fetched at their current versions and inspected:

- Adachi–Chan–Kimura–Tsukamoto, *Tilting theoretic approach to
  quasi-hereditary structures*, arXiv:2507.16575v1. Its main theorem
  characterizes characteristic tilting modules for quasi-hereditary
  structures through IS-tilting. It does not establish the signed,
  fully-stratified assertion of Conjecture 4.15.
- Wiggins, *Stratifications of abelian categories*, arXiv:2303.14925v3
  (31 August 2026), especially source lines 733–772 and the section
  beginning at line 2742. It characterizes epsilon-stratification using
  exact recollement functors and degree-two extension comparison; it
  does not settle the epsilon-tilting conjecture.
- Bodzenta–Bondal, *Highest weight categories via pairs of dual
  exceptional sequences*, arXiv:2601.22004v1, introduction and main
  highest-weight criteria. Its exceptional-sequence and geometric
  tilting results do not settle the general fully-stratified assertion.

Focused searches for the conjecture's name, number, counterexamples and
errata found the original statement and its restricted Lemma 4.38, without
an identified later exact resolution. Brundan's current publication page
links v4, and his author-hosted memoir-format PDF also retains the
conjecture in its searchable text. The exact hypotheses here are taken
from the versioned TeX source, not inferred from PDF extraction. No claim
of publication priority or exhaustive full-text screening of all 65
records is made.

This is source and target eligibility work. No independent mathematical
audit of the constructing agent's proof was performed by /root.

## Canonical implications

Claim 195 records the failure of both finite-dimension implications in
Brundan–Stroppel Conjecture 4.15. The example is a connected hereditary
algebra with two nonzero strata, including a nonsemisimple stratum.
This supplies the full counterexample required by the ninth campaign.
The claim catalog, map, ledger, campaign record and settled-conjecture
index change in this checkpoint. The author proof over C and the author-run
F_3 certificate retain their distinct scopes. No independent proof audit,
lead mathematical recheck, owner checking or manuscript editing occurred.
