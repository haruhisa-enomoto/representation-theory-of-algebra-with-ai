# What remains in the Auslander, ARS and FD Atlas lists

Date: 2026-10-12T16:48:54+09:00
Agent: OpenAI coding assistant

## Correction later on October 12: Donovan

The owner identified a missed OpenAI source. Family 203 claims a **full positive
solution**, not a refutation, of Donovan's conjecture over every algebraically
closed field of positive characteristic. Its theorem statement matches the
Atlas scope; correctness is unverified here. See the [source check](../../fd-atlas-problem-resolution/notes/2026-10-12-172655-openai-donovan-positive-claim-source-check.md).
The inclusion of Donovan among ordinary open targets below and the subsequent
chat forecast are superseded by this discovery. The certified 30/70 count is
unchanged pending stronger evidence; no proof audit is asserted.

## Scope and conclusion

This is an owner-requested catch-up, not a new research allocation or an
independent audit of existing proofs. It assumes familiarity with finite
modules, Ext, approximation subcategories and stable/derived equivalence.
Unless specified otherwise, A is a finite-dimensional algebra over a field k
and modules are finite left modules. Artin-algebra statements retain their
larger original scope. The identifiers below are repository coordinates.

The major surviving homological questions are **Cartan determinant,
Gorenstein symmetry, Extension, finite-pd Boundedness, and stable-equivalence
simple counting**. For structural work beyond those flagships, the best
remaining groups are **relative projective/injective finiteness and counting,
representation dimension under corners, global-dimension bounds, and tame
AR-component structure**.

The Atlas index records **30 of 70 exact statements resolved**. Its 40
nonclosed entries are not 40 independent open conjectures: some are
classification programs, some overlap, and several have only arbitrary-field
or Artin-base boundaries remaining. Agent proofs, audited external preprints,
and classical published results must not be conflated.

## The changed homological landscape

The primary evidence is the [OpenAI three-paper audit](../../openai-homological-counterexample-audit/notes/2026-10-07-085615-three-paper-proof-audit.md)
and its [consequences](../../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md).
The source is a frozen external preprint repository, not a claim of refereed
publication or community acceptance. Its main results have recorded independent
agent audits and formal checks at the stated source scope; none is owner-checked.

- Finitistic dimension is refuted, including over C by the external source.
  The [every-field extension](../../openai-homological-counterexample-audit/CLAIMS.md#5-infinite-finitistic-dimension-over-every-field), including finite fields, is separately proved/agent.
- Homological ARC, symmetric Tachikawa II, Nakayama, generalized and strong
  Nakayama, Auslander–Gorenstein, unrestricted Boundedness and Wakamatsu
  tilting are refuted in their universal scope. These are not independent
  new discoveries of this catch-up.
- The independently audited external ARC/Tachikawa witnesses use
  F₂(q,H₁,H₂) and its extensions. The [later constructing-agent result](../../auslander-reiten-counterexample/CLAIMS.md#3-symmetric-tachikawa-ii-and-arc-counterexamples-over-every-field-with-an-element-of-infinite-multiplicative-order)
  covers every field with an element of infinite multiplicative order,
  including Q and C. The latter has not acquired the external proof audit's
  evidence grade. Finite fields and their algebraic extensions remain outside
  that construction.
- Full-rank finite-pd self-orthogonal modules need not be tilting
  (Chang–Tang; FDA23-054/AUS-029). This does **not** refute the finite-pd
  summand bound FDA23-049.
- General twisted periodicity does not imply periodicity (FDA23-017), but
  the finite-global-dimension twisted fractionally Calabi–Yau question
  FDA23-012 is not thereby settled.
- Hom order versus virtual degeneration (FDA23-066), derived
  global-dimension interpolation (FDA23-044), and the literal strict-wildness
  degeneration hierarchy (FDA23-069) have recorded agent refutations.
  Their neighboring boundedness and openness questions remain distinct.

### Auslander status corrections found in this pass

The Auslander index, dossiers and machine-readable catalog lagged behind the
October 7 audit. AUS-018, 019, 020 and 023 must be refuted, not open;
AUS-025 is refuted without a finite-injective-dimension hypothesis, while
its finite-id branch remains open. AUS-022's old question/JSON summaries also
needed synchronization. The corresponding ARS coordinates are C8 (NC),
C9 (GNC's simple-Ext form), C10 (ARC), and C11 (FDC); some older Auslander
cross-references had these numbers wrong.

Two further immediate consequences remove apparent candidates:

1. **AUS-033 is refuted.** Let Γ be the audited nonselfinjective algebra of
   infinite dominant dimension. Its regular injective terms are projective,
   so Γ satisfies every Auslander–Gorenstein inequality. The audited
   construction gives finite modules of projective dimension n for all n.
   If P^∞(Γ) were contravariantly finite, the Auslander–Reiten theorem would
   give finite little finitistic dimension, a contradiction. The required
   approximation theorem and the stronger source-class equivalence were
   already recorded in AUS-030 and AUS-033. This is a proved/agent consequence
   of the audited witness, not a newly constructed counterexample.
2. **AUS-035 is refuted.** Take Y=inj Γ. It is covariantly finite and
   coresolving: injective envelopes give left approximations, and extensions
   and monomorphisms between injectives split. Its inherited exact structure
   is split, so every indecomposable injective is relatively projective.
   Successive minimal left approximations of Γ give its ordinary minimal
   injective resolution. The audited GNC witness omits a nonprojective
   indecomposable injective from that resolution. Thus the required exhaustion
   fails. This is a proved/agent specialization of the existing witness.

These deductions do not refute AUS-036 or AUS-037. The unequal-count exact
category in the October 7 consequence note has not been shown functorially
finite in the ambient finite-module category. Dropping that hypothesis would
answer a different question.

## Recommended surviving questions

These are assessments of mathematical interest, not new owner priorities or
permission to resume or reassign any campaign.

### 1. Three classical homological flagships

- **Cartan determinant — ARS C6 / FDA23-028.** Does finite global dimension
  imply det C_A=1? The representation-finite algebraically closed case is
  closed in the repository and stated in Enomoto's arXiv:2608.23132v1;
  unrestricted representation-infinite algebras remain. The [current proof
  frontier](../../cartan-determinant-proof/LEDGER.md) includes the open
  (number of simples, global dimension) cells (2,4) and (3,3).
- **Gorenstein symmetry — AUS-021 / ARS C13 / FDA23-018.** Does finiteness
  of id(_A A) imply finiteness of id(A_A)? The claimed general proof
  arXiv:2607.28011 was withdrawn. Auslander-condition positive results do
  not settle the general problem. Both regular injective dimensions of the
  audited Nakayama witness are infinite, so it is not a counterexample here.
  [The self-injective-dimension-two case remains open](../../gorenstein-symmetry-proof/LEDGER.md).
- **Extension / very strong no-loop — FDA23-038.** For a simple S, does
  Ext¹(S,S)≠0 imply Extⁿ(S,S)≠0 for infinitely many n? The strong no-loop
  theorem only gives infinite projective dimension in its field scope.
  It does not force infinitely many self-extensions. The [current campaign](../../extension-conjecture-proof/LEDGER.md)
  has no counterexample.

### 2. Counting after the counterexamples

- **Finite-pd Boundedness — FDA23-049 / the dual finite-id branch of AUS-025.**
  If Ext^{>0}(M,M)=0 and pd M<∞, must the number of indecomposable summand
  types of M be at most the number of simples of A? This survives both the
  unrestricted Boundedness refutation and the full-rank noncompletion
  examples. The pd≤1 case is known. [Owning thread](../../boundedness-counterexample/LEDGER.md).
- **Stable simple counting — AUS-048 / ARS C5.** Does an arbitrary stable
  equivalence preserve the number of nonprojective simple modules? This is
  **not** the refuted self-extension ARC. It remains open even over
  algebraically closed fields; representation-finite and Frobenius-finite
  cases are known. Do not add a triangle-compatible or Morita-type hypothesis
  silently. [Owning thread](../../stable-simple-rank/LEDGER.md).
- **Relative finiteness — AUS-036.** Must an extension-closed functorially
  finite C⊆mod A have finitely many indecomposable Ext-projectives and
  Ext-injectives? The recorded agent equivalence is finite type of every
  functorially finite rigid subcategory. Positive cases include repdim A≤3
  over every field; the general problem remains.
- **Relative equality — AUS-037, with AUS-026's general-cotilting rank
  question nearby.** If both relative sets above are finite, must their
  cardinalities agree? The approximation hypothesis is essential to the
  surviving question. The [resolving PIC investigation](../../resolving-pic/LEDGER.md)
  isolates the contravariantly finite resolving case, equivalently a rank
  question for good Wakamatsu tilting modules at proved/agent level.
  Stable simple-count invariance implies that restricted counting assertion
  over a field; the full reverse implication remains unproved.
- **Iyama's infinite two-sided maximal Ext¹-orthogonal family — FDA23-050.**
  Does there exist an infinite family of finite indecomposables whose additive
  closure equals both its left and right Ext¹-perpendiculars? Mere infinite
  rigidity is insufficient. The recorded Beilinson P² and Kronecker-tensor
  examples fail the maximality requirements. This is a particularly attractive
  construction problem complementary to relative finiteness, but its frozen
  formulation does not assume functorial finiteness.

### 3. Representation dimension and global dimension

- **Corners — AUS-010:** repdim(eAe)≤repdim(A)? The current agent results
  prove this for torsionless-finite A and show that Oppermann lower bounds
  ascend from eAe to A. No general solution is recorded. This is the existing
  owner-selected Auslander target, not a new allocation.
- **Comparison with global dimension — AUS-006:** repdim(A)≤gldim(A)+2?
  Additional-hypothesis theorems are recorded; a general settlement has not
  been certified. This historical-source status is less recently checked
  than the flagship homological nodes.
- **Auslander versus triangular algebra — AUS-014:** for nonsemisimple
  representation-finite A and an additive generator G, is
  repdim End_A(G)=repdim T₂(A)? The semisimple wording exception is already
  known and is not the substantive target.
- **Fixed-quiver bounds — FDA23-041/042:** for a fixed Q, bound the dimensions
  and finite global dimensions of all admissible quotients kQ/I. The two
  finiteness assertions and the implication between them are distinct.
- **Linear numerical bound — FDA23-043:** if gldim A<∞, is gldim A≤dim_k A?
  The recorded Koszul theorem and small-quiver cases are not a general proof.
- **Derived-class boundedness — FDA23-045:** for a fixed finite-global-
  dimension A, are the global dimensions of all derived-equivalent algebras
  bounded? Failure of interpolation does not imply unboundedness. A bound
  for quadratic monomial representatives is recorded, not for all representatives.

### 4. Tameness, AR theory and deformation

The cleanest remaining Atlas statements in this group are:

- FDA23-006: does τ-tameness imply tameness? Here τ-tame means all but
  finitely many indecomposables of each dimension satisfy τM≅M, not
  τ-tilting finiteness.
- FDA23-061: does exponential length growth along an actual τ-orbit force
  wildness? Exponential syzygy growth is not a substitute.
- FDA23-065 (Brenner): over a tame algebra, are there at most five
  indecomposable middle summands in every AR sequence, with a
  projective-injective summand whenever there are five?
- FDA23-067: is the tame locus Zariski open in the variety of d-dimensional
  algebra structures? FDA23-068 asks the finer bounded-domesticity question.
- FDA23-062/063/064: respectively, homogeneous tubes for 1-domestic
  algebras; the two proposed shapes of non-tube regular tame components;
  and Liu's Z A∞ conclusion from infinitely many equal-length modules
  in one stable component.
- FDA23-005: tame polynomial growth versus linear growth; FDA23-010/011:
  controlled and endomorphism versions of wildness. These remain in the
  catalog, with no general resolution certified by its recorded searches.

Further significant directions include Donovan's conjecture (FDA23-015),
twisted fractional Calabi–Yau periodicity (FDA23-012), and the minimal-wild
more-than-ten-simples question (FDA23-023). They are not newly allocated here.
FDA23-057 also survives, but is another formulation of Gorenstein symmetry,
not an independent generic rank problem. Indeed DA is injective, so its
self-orthogonality is automatic, and pd(_A DA)=id(A_A). If DA is tilting,
a finite add(DA)-coresolution of A gives id(_A A)<∞. Conversely, when both
regular injective dimensions are finite, the finite injective resolution of
_A A is an add(DA)-coresolution, so DA is tilting. Passing to the opposite
algebra gives the other orientation of symmetry.

## What the ARS list now looks like

Over algebraically closed fields, the main still-open yes/no conjectures in
the terminal list are **C5, C6 and C13**. C1–C4 and C7 are closed at that
field scope; C8–C12 are refuted universally. The general Artin/imperfect-field
boundaries of C1–C4 and C7 remain separate.

Chang–Tang [arXiv:2607.24466v2](https://arxiv.org/abs/2607.24466v2),
`C3-perfect-field-v7.tex`, lines 153–164, states the infinite-component theorem
for perfect fields and still distinguishes the general Artin conjecture.
Thus C2/C3 and FDA23-059/060 are not attractive new algebraically closed targets.

Among P1–P11, general stable-equivalence lifting criteria (P7(a,b), and the
perfect-field boundary of P7(c)) and symmetry under stable equivalence (P11)
remain substantial. P3 and P10 are closed in full Artin scope; P5 is solved
in its field-algebra setting. P1/P2 have split-field algorithms, and
P4/P6/P9 have recorded algebraically closed decision criteria; P8 is closed
over infinite split fields. A structural classification beyond a decision
procedure is a different remaining task and should be stated as such.

## Verification limits and sources

Read all three frozen question catalogs, status indexes and current ledgers;
followed the October 7 external audit, October 9–10 field extensions, and
October 11 resolving-counting state. The [October 1 literature screen](../../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md)
is reused with its own explicit limits. Existing agent arguments were not
independently re-audited.

Fresh forward-citation queries on October 12 for Chang–Tang 2607.24466 and
Xi–Zhang 2207.10848 completed both Semantic Scholar and OpenAlex pagination.
They returned respectively zero and six merged citations. The latter were
older adjacent papers, not a discovered general settlement. The lookup used
the cached v4 identifier for Xi–Zhang; the owning stable-count thread already
records v5 and its 2026 published version. Citation providers identify the
work rather than certify its newest revision or exhaust all scholarly
coverage. No comprehensive new web audit of every surviving entry is claimed.
Raw query responses are disposable scratch, not computation certificates.

## Canonical implications

Synchronize AUS-018/019/020/022/023/025/033/035 across STATUS.md,
QUESTIONS.md, QUESTIONS.json and their dossiers; repair the affected ARS
crosswalk numbers. Retain source statements, narrow positive results and
prior proof provenance. Link this catch-up from the Auslander ledger and
crosswalk, and remove its present-facing suggestion to attack AUS-035.
Clarify FDA23-057's equivalent-strength relation to Gorenstein symmetry in
its dossier and the Atlas index. No new thread, manuscript, claim-catalog
theorem, campaign allocation, owner priority or Atlas resolution count is
created.
