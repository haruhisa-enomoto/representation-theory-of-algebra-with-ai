# Literature replacements in the revised magnitude proof

Date: 2026-09-29T20:49:35+09:00
Agent: Codex (GPT-6)

Scope: a source-based response to the writer's citation audit, identifying
proofs that can be delegated to literature. This is a handoff for the writer,
not a manuscript revision, a new proof audit, or a comprehensive novelty
search. It assumes familiarity with almost split sequences and the current
paper's notation. Statements below about source coverage concern the checked
passages; the audit's remaining proposed locators are not all independently
certified here.

## Revision and conclusion

The checked working TeX has blob
`124ecd70b1018162988d56f065e8b63c122e0e5d`, exactly the revision named in
CITATION-AUDIT.md.
Both contain uncommitted work by the writer and were left untouched.
`WRITING-STATE.md` identifies an earlier source, so the actual TeX and its
hash take precedence for this comparison. The current paper has six sections
and Appendix A; Appendix B has been deleted. The poset result is now
introductory Theorem B. The organization paragraph explicitly distinguishes
the RV-independent proof of Theorem A from the RV-dependent general poset
theorem.

The proposed delegation is worthwhile. The strongest additional replacement
is Proposition 3.8: Hoshino's original paper states both halves of the result
and even contains its local-endomorphism-ring argument. This can be cited
directly, rather than merely acknowledged through RV as proposed in K6.
The graded almost split sequence construction can also be delegated, but
the finite-interval argument preserving nonprojective middle summands must
remain. Neither replacement introduces an RV dependency.

## Decisions on proof replacements

| Audit item / current result | Recommended treatment |
| --- | --- |
| K6: Proposition 3.8, `lem:relative-ar` | Cite Hoshino, §1, Lemmas 2(2) and 3(2), with a short identification of the torsion functors. Its proof can be removed. |
| A1: Proposition 6.5, `prop:ar-transfer` | Replace the first two proof paragraphs by Gordon–Green's graded AR correspondence and interval restriction. Retain the final argument about nonprojective middle summands. |
| A2: Theorem 4.5, `thm:poset-magnitude` | Cite RV §8 for the equivalences involving width, total dimension, and length. Retain the magnitude computation and the verification needed to apply the height count. |
| A3: Lemma 4.4, `lem:two-chains` | Gabriel–Roiter supplies a replacement in the standing algebraically closed setting, with a matrix-to-subspace translation. My preference is a short two-filtration explanation with credit, rather than the current detailed induction. |
| A4: Proposition 3.2, `lem:surviving-arrows` | Keep the indecomposable/Krull–Schmidt argument. Compress the irreducible-space calculation using Iyama II §1.3(5) and the observation that the killed ideal lies in the radical square between surviving indecomposables. |

These are recommendations, not owner-approved manuscript changes.

### Hoshino gives the relative sequences directly

The primary source is Mitsuo Hoshino, *On splitting torsion theories induced
by tilting modules*, Communications in Algebra **11**(4) (1983), **427–439**,
[DOI](https://doi.org/10.1080/00927878308822856). The audit inherited
427–441 from RV's bibliography; the original title page and the publisher
give 427–439.

Hoshino's §1 concerns arbitrary torsion pairs over an Artin algebra. It does
not require the torsion pair to come from a tilting module; that assumption
is introduced only after Lemma 3, on p. 432. Lemma 2(2), pp. 430–432,
states that for a non-Ext-projective indecomposable Y in a torsion class
with torsion radical t, applying t to its ambient almost split sequence
gives its almost split sequence in the torsion class, and t(τY) is
indecomposable. Lemma 3(2), p. 432, gives the torsion-free quotient version.
Hoshino credits the two lemmas as essentially due to Auslander–Smalø; this
check does not establish an earlier precise locator in that source.

For the paper's Serre subcategory S = mod B of mod A:

- Regard S as a torsion class. Its torsion radical is i^!, the largest
  S-submodule. Since S is extension-closed, Ext-projectivity in S is
  projectivity as a B-module. Lemma 2(2) gives the first half of
  Proposition 3.8, including minimality and τ_B Y = i^!(τ_A Y).
- Regard S as a torsion-free class for the other torsion pair. The
  torsion-free quotient functor is i^*, the largest S-quotient. Lemma 3(2)
  gives the dual half. These are two torsion pairs, not a claim that S
  is both halves of one pair.

This supplies a short specialization after the stated proposition. There
is no need to reproduce the proof merely to express it in adjoint notation.
Moreover, Hoshino p. 431 already uses the surjective ring map
End(τY) → End(t(τY)) to prove indecomposability. That proof mechanism should
also be credited if the paper elects to keep its proof.

The ARS exercise in K6 is a useful comparison, but its statement for a
general ideal allows an additional split injective summand. It is not the
best exact citation for the stronger minimality assertion in our Serre
setting. Hoshino is the precise source and is independent of RV.

Checked evidence: `references/derived/text/hoshino-splitting-torsion-theories.txt`,
§1, with source images of printed pp. 430–432 in
`references/derived/pages/magnitude-citation-hoshino/`.

### Gordon–Green removes the graded AR construction

In Gordon–Green, *Representation theory of graded Artin algebras*,
J. Algebra **76** (1982), 138–152, Theorem 3.5 (p. 147) gives almost split
sequences in the category of finitely generated graded modules and says
that forgetting the grading sends them to almost split sequences. Lemma
3.6 (pp. 147–148) places a simultaneous shift of such a sequence in a
sufficiently long interval category, where it remains almost split.

Their gradings are by Z, and their gr^d(Λ) means modules supported in
[0,d] (p. 139). Thus our nonnegatively graded finite-dimensional R is
covered. The graded lifts needed for every ungraded indecomposable have
already been supplied in Proposition 5.3. The source's use of left modules,
where relevant, is transferred to our right-module convention by passing
to the opposite algebra.

Retain the final paragraph of Proposition 6.5. An almost split sequence
lying in an interval does not by itself say that every middle summand
which was nonprojective over R stays nonprojective there. For each such
summand, include a graded nonsplit epimorphism onto its particular shift,
for example the graded almost split sequence ending there. Translate each
finite collection together and put all its supports in one sufficiently
large interval. This gives the uniform inequality β(R) ≤ β(R_m).
The citation must not be described as a theorem already stating this
inequality.

Checked evidence: the audit's GG2 text derivative, pp. 139, 147–148;
Theorem 3.5 and Lemma 3.6 visually checked on printed p. 147 in
`references/derived/pages/magnitude-citation-gordon-green/`.

### The two poset replacements have different roles

RV §8, pp. 237–238, already states width ≤ 2, one-dimensional total spaces
of all indecomposables, and length equal to the poset cardinality as
equivalent conditions. Theorem 4.5 already uses RV, so its three-line
example and separate two-chain implication can be replaced by that
citation. The formula χ(T-Sp) = 1 + L − |T| and its derivation stay.
The inequality L ≥ |T| occurs immediately before the proposition, so
the citation for it should include that preceding discussion.

Gabriel–Roiter, *Representations of finite-dimensional algebras*, EMS 73
(1992), §5.2, Corollary, p. 47, says that width at most two forces all
indecomposable matrix representations to be elementary. Their list of
elementary representations in §5.1, p. 46, has total-space coordinate
d_0 equal to 0 or 1. A subspace representation is encoded by matrices
whose columns generate each indexed subspace modulo the subspaces below
it. Block direct sums of these matrices give direct sums of subspace
representations (using the opposite poset if required by the matrix-order
convention; width is unchanged). The d_0 = 0 elementary representation
contributes no total space, so all nonzero subspace summands have total
dimension one.
This explains the required dictionary; the two categories should not
simply be called identical.

There are two qualifications. First, GR assumes an algebraically closed
field from §4 onward (p. 34). This covers the standing assumptions of
Lemma 4.4 and Appendix A; it should not be quoted without qualification
as an arbitrary-field statement. The arbitrary-field Theorem 4.5 can
instead use RV as in A2. Second, RV independence follows here from GR's
actual elementary elimination proof through Lemma 5.1 and Proposition
5.2, not merely because the bibliography key is different.

For exposition I would keep the short explanation: Dilworth gives two
chains; their two filtrations admit a common adapted basis; its basis
lines give the decomposition. The long intersection-by-intersection
induction is dispensable. This preserves the conceptual reason and its
arbitrary-field validity. If the writer wants to remove that argument
entirely, GR can be used with the qualifications just given.

Checked evidence: the existing RV derivative, §8; GR
`gabriel-roiter-finitely-spaced-chapter4.txt`, printed pp. 34, 46–47,
including the elementary proof preceding its corollary.

### Iyama supports a short quotient argument

Iyama II §1.3(5), pp. 453–454, gives the radical-power formula for an
additive ideal quotient. It is stated before assuming that the category
is a τ-category. Combine it with

    [U](X,Y) ⊆ rad_C²(X,Y)

for indecomposables X,Y outside U: both factors through an indecomposable
of U are radical. The irreducible-space isomorphism follows immediately.
This replaces the longer radical-surjectivity calculation while retaining
the paper's general Hom-finite Krull–Schmidt scope.

Iyama II §1.4(3) and its proof on p. 455 explicitly use the same observation
for AR species, but that statement assumes a τ-category. Cite §1.3(5)
for the general calculation and §1.4(3) as the corresponding τ-category
statement, rather than using the latter alone for Proposition 3.2.

## Attribution and arguments to retain

The following important corrections in the audit are supported by the
passages checked here:

- BHK Conjecture A concerns bound path algebras over an arbitrary field.
  The introduction and the sentence before the final theorem should say
  that this paper proves it over an algebraically closed field. BHK's
  introductory theorems already include the radical-square-zero and
  self-injective cases. Their Lemma 1.9 gives the module-category mesh
  count, and its proof uses simple-functor resolutions and the Euler form.
- Proposition 2.15 should be presented as the τ-category extension of
  that magnitude argument. Iyama IV's proof of Theorem 4.3, p. 726,
  already gives the matrix-inverse calculation through the corresponding
  exact functor sequence. Keep the explanatory functor proof with credit.
- The forward implication β ≤ 2 ⇒ biserial comes from Auslander–Reiten,
  *Uniserial functors*, Theorem 4.7; Skowroński–Waschbüsch explicitly
  identifies its result as supplying the converse on p. 173. Cite both,
  retaining Gabriel's one-sided observation on SW p. 172.
- Leinster's *The magnitude of metric spaces*, Documenta Mathematica
  **18** (2013), 857–905, §1.3, is the appropriate reference for the
  enriched definition. Its published text and bibliographic data were
  checked at [EMS Press](https://ems.press/content/serial-article-files/26195).

For K7, the appropriate description of G is the subspace-coordinate
realization of RV's restricted-Yoneda functor (Theorem 3, p. 221, read
with §7). The maps from the boundary objects give the subspaces used in
our normalization. This credits the construction while keeping the
different proof of essential surjectivity in Appendix A.3.

Keep the compensation proof, the Serre magnitude identity, the height
sum and magnitude formula, the interval error estimate, the separated
interval argument, and the direct Appendix A arguments needed for RV
independence. The classical origin of graded modules and finite covering
intervals does not by itself provide the paper's asymptotic arrow count
or its application to magnitude. No new search here establishes priority
for these deductions. Optional comparisons with Beilinson algebras need
not enlarge this revision's bibliography.

## Canonical implications

The almost split restriction component of Claim 129 has a precise
classical source in Hoshino's Lemmas 2–3; its combined recollement and
quotient package retains its existing proved/agent status. Claim 130 can
likewise cite Gordon–Green's graded almost split sequences while keeping
the finite-interval β comparison as a deduction. No theorem proof is
independently audited or upgraded to owner-checked by this source check.
The current manuscript state and these replacement recommendations are
recorded in the ledger and active state; no live paper files are edited.

Record checks: the manuscript hash remained unchanged, and the owned
record diff has no whitespace errors. The strict catalog check still reports
the pre-existing supersession entry at Claim 105 and size warnings at
Claims 28, 76, 89, and 92; the changes here affect only source provenance
for Claims 129–130. No computation or `data/` output was produced.
